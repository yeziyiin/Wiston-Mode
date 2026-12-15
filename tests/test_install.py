"""Exercise the CLI from a separate working directory with a fresh user profile."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
PACKS = ("core", "engineering", "dingtalk", "integrations", "archive")


def names(folder):
    return {entry.parent.name for entry in folder.glob("*/SKILL.md")}


class InstallTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.home = self.base / "用户 profile"
        self.home.mkdir()
        self.skills = self.home / ".agents/skills"
        self.target = self.base / "示例项目/.agents/skills"

    def cli(self, *args, ok=True, root=ROOT):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        env.pop("PYTHONPATH", None)
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", root / "wiston.py", *args],
            cwd=self.base, env=env, capture_output=True, text=True, encoding="utf-8",
            timeout=60,
        )
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback (most recent call last)", output)
        self.assertEqual(result.returncode == 0, ok, (args, output))
        return output

    def test_discover_and_plan_without_writes(self):
        listing = self.cli("list")
        for pack in PACKS:
            self.assertIn(pack, listing)
        self.cli("verify")
        self.cli("plan")
        self.cli("plan", "engineering", "--target", self.target)
        self.cli("check", ok=False)
        self.assertEqual(list(self.base.rglob("*")), [self.home])

    def test_default_install_is_core_only_and_repeatable(self):
        for _ in range(2):
            self.cli("install")
            self.cli("check")
            self.assertEqual(names(self.skills), names(ROOT / "skills"))
            self.assertEqual(len(names(self.skills)), 9)

    def test_custom_target_resolves_dependencies(self):
        self.cli("install", "implement", "--target", "relative", ok=False)
        self.assertFalse((self.base / "relative").exists())
        self.cli("install", "implement", "--target", self.target)
        self.assertEqual(names(self.target), {"implement", "tdd", "code-review"})
        self.cli("check", "implement", "--target", self.target)
        self.assertFalse(self.skills.exists())

    def test_one_dingtalk_skill_brings_shared_references(self):
        self.cli("install", "dingtalk-doc")
        self.assertEqual(names(self.skills), names(ROOT / "packs/dingtalk"))
        self.assertTrue((self.skills / "dingtalk-aicard/references/protocol/NOTICE").is_file())
        self.cli("check", "dingtalk")

    def test_complete_install(self):
        self.cli("install", *PACKS)
        expected = names(ROOT / "skills")
        for pack in PACKS[1:]:
            expected.update(names(ROOT / "packs" / pack))
        self.assertEqual(len(expected), 61)
        self.assertEqual(names(self.skills), expected)
        self.cli("check", *PACKS)

    def test_conflict_prevents_entire_batch(self):
        old = self.skills / "wiston-mode/SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_bytes(b"local changes")
        for action in ("plan", "install", "check"):
            self.cli(action, "engineering", "core", ok=False)
            self.assertEqual(list(self.skills.iterdir()), [old.parent])
            self.assertEqual(old.read_bytes(), b"local changes")

    def test_reject_unknown_and_path_selectors(self):
        for selector in ("unknown-pack", "../skills", str(self.base / "elsewhere")):
            self.cli("install", "core", selector, ok=False)
        self.assertEqual(list(self.base.rglob("*")), [self.home])

    def test_agent_links_reuse_shared_install(self):
        args = ("--agent", "claude", "--agent", "copilot")
        self.cli("install", *args, "--target", self.target, ok=False)
        self.assertEqual(list(self.base.rglob("*")), [self.home])
        self.cli("plan", *args)
        self.assertFalse(any(self.home.iterdir()))
        self.cli("install", *args)
        self.cli("install", *args)
        self.cli("check", *args)
        for agent in ("claude", "copilot"):
            folder = self.home / f".{agent}/skills"
            for name in names(ROOT / "skills"):
                self.assertTrue((folder / name).samefile(self.skills / name))

    def test_skill_directory_link_cannot_redirect_install(self):
        outside = self.base / "unrelated"
        outside.mkdir()
        self.skills.mkdir(parents=True)
        link = self.skills / "wiston-mode"
        if os.name == "nt":
            import _winapi
            _winapi.CreateJunction(str(outside), str(link))
        else:
            link.symlink_to(outside, target_is_directory=True)
        self.cli("install", ok=False)
        self.assertTrue(link.samefile(outside))
        self.assertFalse(any(outside.iterdir()))
        self.assertEqual(list(self.skills.iterdir()), [link])

    def test_profile_cannot_overlap_shared_skill(self):
        local = self.skills / "architect"
        local.mkdir(parents=True)
        profile = self.home / ".claude"
        if os.name == "nt":
            import _winapi
            _winapi.CreateJunction(str(local), str(profile))
        else:
            profile.symlink_to(local, target_is_directory=True)
        self.cli("install", "tdd", "--agent", "claude", ok=False)
        self.assertFalse(any(local.iterdir()))
        self.assertEqual(list(self.skills.iterdir()), [local])

    def test_agent_conflict_precedes_shared_writes(self):
        entry = self.home / ".workbuddy/skills/handoff/SKILL.md"
        entry.parent.mkdir(parents=True)
        entry.write_bytes(b"local handoff")
        self.cli("install", "--agent", "claude", "--agent", "workbuddy", ok=False)
        self.assertEqual(entry.read_bytes(), b"local handoff")
        self.assertFalse(self.skills.exists())
        self.assertFalse((self.home / ".claude").exists())

    def test_nested_target_is_rejected(self):
        old = self.skills / "custom/SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_bytes(b"local skill")
        self.cli("install", "core", "--target", old.parent / "nested/skills", ok=False)
        self.assertEqual(list(old.parent.iterdir()), [old])

    def test_partial_install_can_be_resumed(self):
        self.cli("install", "tdd")
        self.cli("check", "implement", ok=False)
        self.cli("install", "implement")
        self.cli("check", "implement")
        notice = self.skills / "tdd/licenses/mattpocock-MIT.txt"
        self.assertEqual(notice.read_bytes(), (ROOT / "licenses/mattpocock-MIT.txt").read_bytes())

    def test_tampered_bundle_cannot_be_installed(self):
        copy = self.base / "source"
        copy.mkdir()
        for path in ROOT.iterdir():
            if path.is_file():
                shutil.copy2(path, copy)
        for folder in ("skills", "packs", "licenses"):
            shutil.copytree(ROOT / folder, copy / folder)
        self.cli("verify", root=copy)
        (copy / "skills/wiston-mode/SKILL.md").write_bytes(b"corrupt")
        self.cli("verify", root=copy, ok=False)
        self.cli("install", root=copy, ok=False)
        self.assertFalse(self.skills.exists())


if __name__ == "__main__":
    unittest.main()
