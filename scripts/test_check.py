"""Check public documentation entry points, exclusions and links."""

from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check


class DocumentationCheckTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.docs = self.root / "docs"
        self.docs.mkdir()
        for name in ["AGENTS.md", "ARCHITECTURE.md", "CLAUDE.md", "README.md",
                     "docs/index.md"]:
            (self.root / name).write_text("# Documentation\n", encoding="utf-8")
        patches = patch.multiple(check, ROOT=self.root, DOCS=self.docs,
                                 PRIVATE=self.docs / "security")
        patches.start()
        self.addCleanup(patches.stop)

    def test_temporary_references_are_excluded(self):
        references = self.docs / "temp" / "nested"
        references.mkdir(parents=True)
        (references / "reference.md").write_text("[Example](missing.md)\n",
                                                  encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            check.check()

    def make_spec(self):
        specs = self.docs / "specs"
        spec = specs / "0001-example"
        plans = spec / "plans"
        plans.mkdir(parents=True)
        (specs / "index.md").write_text("# Specs\n", encoding="utf-8")
        (spec / "spec.md").write_text(
            "# Spec\n[PR plan](plans/PR-01-example.md)\n", encoding="utf-8")
        (plans / "PR-01-example.md").write_text(
            "# PR plan\n[Spec](../spec.md)\n", encoding="utf-8")
        return spec

    def test_spec_and_plans_need_no_duplicate_indexes(self):
        self.make_spec()
        with redirect_stdout(io.StringIO()):
            check.check()

    def test_spec_entry_is_required(self):
        spec = self.make_spec()
        (spec / "spec.md").unlink()
        with self.assertRaisesRegex(SystemExit, "Missing document: .*spec.md"):
            check.check()

    def test_pr_plan_links_are_checked(self):
        spec = self.make_spec()
        (spec / "plans" / "PR-01-example.md").write_text(
            "[Missing](missing.md)\n", encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "invalid local link: missing.md"):
            check.check()

    def test_other_documentation_still_requires_indexes(self):
        (self.docs / "guides").mkdir()
        with self.assertRaisesRegex(SystemExit, "Missing document: docs/guides/index.md"):
            check.check()

    def test_public_broken_links_still_fail(self):
        (self.docs / "reference.md").write_text("[Example](missing.md)\n",
                                               encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "invalid local link: missing.md"):
            check.check()


if __name__ == "__main__":
    unittest.main()
