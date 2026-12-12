"""Exercise review snapshots in an isolated Git repository."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("candidate.py").resolve()


class CandidateTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env["GIT_CONFIG_GLOBAL"] = os.devnull
        self.env["GIT_CONFIG_NOSYSTEM"] = "1"
        self.git("init", "-q")
        for name in ["old", "gone", "edit"]:
            (self.root / name).write_text(name)
        self.git("add", ".")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "Fixture")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, env=self.env,
                                       text=True).strip()

    def snapshot(self, *args):
        return subprocess.check_output([sys.executable, str(SCRIPT), *args],
                                       cwd=self.root, env=self.env, text=True)

    def test_snapshot_matches_final_tree_without_changing_index(self):
        (self.root / "old").rename(self.root / "renamed file")
        (self.root / "gone").unlink()
        (self.root / "edit").write_text("staged")
        self.git("add", "-A")
        before = self.git("write-tree")
        (self.root / "edit").write_text("final")
        (self.root / "new").write_bytes(b"\x00binary")
        output = self.snapshot("HEAD")
        self.assertEqual(before, self.git("write-tree"))
        self.assertIn("Index differs", output)
        self.assertIn("renamed file", output)
        self.assertIn("gone", output)
        self.git("add", "-A")
        tree = self.git("write-tree")
        self.assertIn("Tree " + tree, output)
        self.assertIn("Index matches", self.snapshot())
        (self.root / "new").write_text("different")
        self.assertNotIn("Tree " + tree, self.snapshot())

    def test_excludes_private_and_ignored_files(self):
        (self.root / ".gitignore").write_text("*.log\n")
        first = self.snapshot()
        (self.root / "test.log").write_text("ignored")
        for folder in ["docs/security", "security"]:
            directory = self.root / folder
            directory.mkdir(parents=True)
            (directory / "fixture").write_text("dummy")
        self.assertEqual(first, self.snapshot())
        (self.root / ".gitignore").write_text("*.log\n/docs/security/\n/security/\n")
        self.assertNotIn("fixture", self.snapshot())


if __name__ == "__main__":
    unittest.main()
