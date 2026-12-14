"""Preview the full working tree and compare it with the staged Git tree."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def git(*args, env=None):
    return subprocess.check_output(
        ["git", *args], env=env, text=True, errors="surrogateescape"
    ).rstrip("\n")


def snapshot(base):
    if git("rev-parse", "--show-prefix"):
        raise SystemExit("Run from the repository root.")
    base = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}")
    private = ["docs/security", "security"]
    if git("ls-files", "--", *private) or git("ls-tree", base, "--", *private):
        raise SystemExit("Private paths are tracked. Stop and involve the owner.")
    if git("ls-files", "--unmerged"):
        raise SystemExit("Resolve index conflicts before review.")

    # Keep both the temporary index and every new object out of the repository.
    with tempfile.TemporaryDirectory() as folder:
        index = Path(folder) / "index"
        objects = Path(folder) / "objects"
        objects.mkdir()
        original = Path(git("rev-parse", "--git-path", "objects")).resolve()
        env = dict(os.environ, GIT_INDEX_FILE=str(index), GIT_OBJECT_DIRECTORY=str(objects),
                   GIT_ALTERNATE_OBJECT_DIRECTORIES=str(original))
        current = Path(git("rev-parse", "--git-path", "index"))
        if current.exists():
            shutil.copyfile(current, index)
        staged = git("write-tree", env=env)
        # Git rejects explicit pathspecs for directories already ignored.
        exclusions = []
        for path in private:
            result = subprocess.run(["git", "check-ignore", "-q", "--", path], env=env)
            if result.returncode == 1:
                exclusions.append(":(exclude)" + path)
            elif result.returncode:
                result.check_returncode()
        git("add", "-A", "--", ".", *exclusions, env=env)
        tree = git("write-tree", env=env)
        changes = git("diff-tree", "-r", "-M", "--name-status", base, tree, env=env)
        print("Base", base)
        print("Tree", tree)
        print("Index matches" if staged == tree else "Index differs")
        if changes:
            print(changes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", nargs="?", default="HEAD")
    try:
        snapshot(parser.parse_args().base)
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.returncode)
