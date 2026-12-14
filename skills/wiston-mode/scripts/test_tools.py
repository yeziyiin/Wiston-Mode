"""Exercise the shared scripts in temporary projects. No real project is modified."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import decision_log
import inventory
import preflight
import workspace


HERE = Path(__file__).resolve().parent


def link_directory(source, dest):
    if os.name == "nt":
        import _winapi
        _winapi.CreateJunction(str(source), str(dest))
    else:
        dest.symlink_to(source, target_is_directory=True)


class ToolsTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "项目 demo"
        self.root.mkdir()
        self.outside = self.base / "other"
        self.outside.mkdir()
        self.values = dict(phase="验证", decision="复用", why="已有接口",
                           evidence="test.py:17", result="通过")

    def cli(self, name, *args, cwd=None, ok=True):
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", HERE / (name + ".py"), *args],
                                cwd=cwd or self.root, text=True, encoding="utf-8", capture_output=True)
        self.assertEqual(ok, result.returncode == 0, result)
        return result.stdout

    def test_workspace_scope(self):
        self.assertEqual(workspace.workspace(self.root), self.root)
        for path in (Path.home(), self.root.anchor, HERE, workspace.INSTALL, workspace.INSTALL.parent):
            with self.subTest(path=path), self.assertRaises(ValueError):
                workspace.workspace(path)
        with self.assertRaises(OSError):
            workspace.workspace(self.root / "does_not_exist")
        for tool in ("preflight", "inventory"):
            self.cli(tool, "--root", HERE, ok=False)

    def test_escape_links(self):
        link = self.root / ".scratch"
        link_directory(self.outside, link)
        with self.assertRaises(ValueError):
            workspace.workspace(link)
        with self.assertRaises(ValueError):
            preflight.groups(self.root, [".scratch/external.md"])
        with self.assertRaises((OSError, ValueError)):
            decision_log.append_decision("demo", root=self.root, **self.values)
        self.assertFalse(list(self.outside.iterdir()))
        (self.outside / "AGENTS.md").touch()
        self.assertEqual([], inventory.inventory(self.root)["files"])

    def test_inventory(self):
        files = {"AGENTS.md": "codex-root", "a/AGENTS.md": "codex-nested",
                 "CLAUDE.md": "tool-rule", ".cursor/rules/layout.mdc": "tool-rule",
                 ".agents/skills/demo/SKILL.md": "skill", ".claude/skills/demo/SKILL.md": "skill",
                 "docs/sub/guide.txt": "project-doc"}
        for relative in [*files, "node_modules/AGENTS.md", ".git/README.md"]:
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("---\nname: demo\n---\n" if path.name == "SKILL.md" else relative)
        result = json.loads(self.cli("inventory", "--json"))
        self.assertEqual(files, {row["path"]: row["category"] for row in result["files"]})
        self.assertEqual(result["duplicates"], [result["skill_collisions"]["demo"]])
        self.assertEqual(result, json.loads(self.cli("inventory", "--root", self.root, "--json", cwd=self.outside)))

    def test_preflight_without_git(self):
        result = self.cli("preflight", "--tools", "new/path.py", ".env")
        self.assertIn("No Git worktree", result)
        self.assertIn("Target new/path.py", result)
        self.assertIn("Potential credential", result)
        self.cli("preflight", "../other", ok=False)
        self.cli("preflight", self.outside, ok=False)

    def test_local_tool_discovery(self):
        with patch("preflight.shutil.which", return_value="dws-from-path"):
            self.assertEqual(preflight.tool_path("dws"), "dws-from-path")
        with patch("preflight.os.environ", {"OBSIDIAN_VAULT": str(self.root)}):
            self.assertEqual(preflight.vault_paths(), [self.root])
        if os.name == "nt":
            bundled = self.root / ".workbuddy/binaries/node/cli-connector-packages/node_modules/dingtalk-workspace-cli/vendor/dws.exe"
            bundled.parent.mkdir(parents=True)
            bundled.touch()
            with patch("preflight.shutil.which", return_value=None), patch("preflight.Path.home", return_value=self.root):
                self.assertEqual(preflight.tool_path("dws"), str(bundled))

    @unittest.skipUnless(shutil.which("git"), "Git unavailable")
    def test_preflight_nested_unborn(self):
        nested = self.root / "sub"
        nested.mkdir()
        for repo in (self.root, nested):
            preflight.git(repo, "init", "-q")
        (nested / "local.md").touch()
        result = self.cli("preflight", "--root", self.root, "new.py", "sub/local.md", "sub/new.py", cwd=self.outside)
        self.assertIn(f"Repository {self.root}", result)
        self.assertIn(f"Repository {nested}", result)
        self.assertIn("? local.md", result)
        self.assertEqual(result.count("HEAD (initial)"), 2)
        self.assertEqual(result.count("Branch "), 2)

    def test_git_unavailable(self):
        (self.root / ".git").mkdir()
        with patch("preflight.shutil.which", return_value=None), patch("builtins.print") as printed:
            preflight.main(["--root", str(self.root)])
            self.assertIn("not verified", str(printed.call_args_list))

    def test_decision_log_cli(self):
        args = ["--task", "task-1"]
        for field, value in self.values.items():
            args.extend(["--" + field, value])
        self.cli("decision_log", *args)
        self.cli("decision_log", "--root", self.root, *args, cwd=self.outside)
        path = self.root / ".scratch/task-1/decisions.tsv"
        rows = path.read_text(encoding="utf-8").splitlines()
        self.assertEqual(3, len(rows))
        self.assertEqual(rows[0], decision_log.HEADER.rstrip())
        self.assertEqual(rows[1].split("\t")[1:], list(self.values.values()))
        self.assertFalse(list(self.outside.iterdir()))

    def test_decision_log_invalid(self):
        for task in ("", "..", "x/y", r"..\x", "c:x", "aux", "con"):
            with self.subTest(task=task), self.assertRaises(ValueError):
                decision_log.append_decision(task, root=self.root, **self.values)
        self.values["result"] = "\t"
        with self.assertRaises(ValueError):
            decision_log.append_decision("demo", root=self.root, **self.values)
        self.assertFalse(list(self.root.iterdir()))

    def test_decision_log_cells(self):
        for marker in "=+-@＝＋－＠":
            self.assertEqual("'" + marker + "x", decision_log.cell(" \ufeff\t" + marker + "x"))
        self.assertEqual("a b", decision_log.cell("a\r\n\tb"))

    def test_decision_log_hardlink(self):
        path = self.root / ".scratch/demo/decisions.tsv"
        path.parent.mkdir(parents=True)
        target = self.outside / "target"
        target.write_bytes(b"old")
        os.link(target, path)
        with self.assertRaises(ValueError):
            decision_log.append_decision("demo", root=self.root, **self.values)
        self.assertEqual(target.read_bytes(), b"old")


if __name__ == "__main__":
    unittest.main()
