"""Check temporary-reference handling in public documentation validation."""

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
        self.root = Path(folder.name)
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

    def test_public_broken_links_still_fail(self):
        (self.docs / "reference.md").write_text("[Example](missing.md)\n",
                                               encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "invalid local link: missing.md"):
            check.check()


if __name__ == "__main__":
    unittest.main()
