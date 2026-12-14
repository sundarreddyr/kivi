"""Validate the public documentation structure and local Markdown links."""

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PRIVATE = DOCS / "security"
LINK = re.compile(r"\]\(([^)]+)\)")


def public_docs():
    yield from ROOT.glob("*.md")
    for folder, children, files in os.walk(DOCS):
        directory = Path(folder)
        if directory == DOCS:
            children[:] = [name for name in children if name not in {"security", "temp"}]
        relative = directory.relative_to(DOCS)
        parts = relative.parts
        is_spec = (len(parts) >= 2 and parts[0] == "specs"
                   and re.fullmatch(r"\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*", parts[1]))
        if is_spec and len(parts) == 2:
            yield directory / "spec.md"
        elif not (is_spec and parts[2:] == ("plans",)):
            yield directory / "index.md"
        for name in files:
            if name.endswith(".md") and name != "index.md":
                yield directory / name


def check():
    errors = []
    documents = set(public_docs())
    required = ("AGENTS.md", "ARCHITECTURE.md", "CLAUDE.md", "README.md")
    documents.update(ROOT / name for name in required)
    documents.add(DOCS / "index.md")
    for doc in sorted(documents):
        relative = doc.relative_to(ROOT)
        if doc.is_symlink() or not doc.is_file():
            errors.append(f"Missing document: {relative}")
            continue
        for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            for link in LINK.findall(line):
                path = link.split("#", 1)[0]
                if not path or re.match(r"^[a-zA-Z][\w+.-]*:", path):
                    continue
                target = (doc.parent / path).resolve()
                if target.is_relative_to(PRIVATE):
                    errors.append(f"{relative}:{number}: link to private records")
                elif not target.is_relative_to(ROOT) or not target.exists():
                    errors.append(f"{relative}:{number}: invalid local link: {link}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Documentation indexes and local Markdown links OK ({len(documents)} files)")


if __name__ == "__main__":
    check()
