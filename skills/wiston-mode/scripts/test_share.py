import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import share


class SharingTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dest = Path(folder.name) / "agent" / "skills"

    def test_dry_run_install_and_reuse(self):
        missing, local = share.attach(share.SOURCE, self.dest)
        self.assertCountEqual(missing, share.NAMES)
        self.assertFalse(self.dest.exists())
        for _ in range(2):
            self.assertEqual(share.attach(share.SOURCE, self.dest, True), ([], []))
        for name in share.NAMES:
            self.assertTrue((self.dest / name).samefile(share.SOURCE / name))

    def test_keep_local_skill(self):
        skill = self.dest / "handoff" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        data = "---\nname: handoff\ndescription: Local notes\n---\nKeep these notes.\n"
        skill.write_text(data, encoding="utf-8")
        self.assertEqual(share.attach(share.SOURCE, self.dest, True), ([], ["handoff"]))
        self.assertEqual(skill.read_text(encoding="utf-8"), data)

    def test_reject_file_conflict_before_writing(self):
        self.dest.mkdir(parents=True)
        (self.dest / "why").touch()
        with self.assertRaisesRegex(ValueError, "Conflict"):
            share.attach(share.SOURCE, self.dest, True)
        self.assertFalse(os.path.lexists(self.dest / "wiston-mode"))


if __name__ == "__main__":
    unittest.main()
