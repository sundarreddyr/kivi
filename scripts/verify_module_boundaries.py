"""Exercise the Maven boundary guard with compile-valid, isolated source fixtures."""

import argparse
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
INPUTS = (
    "pom.xml",
    *(f"{name}/pom.xml" for name in ("core", "kitchen", "wardrobe", "shopping", "capture", "app")),
    "app/src/main/resources/application.properties",
    "app/src/test/java/kivi/ModuleBoundaryIT.java",
)
SOURCE_CASES = {
    "internal-import": ("import kivi.core.internal.Hidden;", "Hidden.value()", "Hidden"),
    "internal-qualified": ("", "kivi.core.internal.Hidden.value()", "Hidden.value"),
    "internal-static-import": (
        "import static kivi.core.internal.Hidden.value;", "value()", "Hidden.value",
    ),
}
CASES = (
    "internal-api-lookalike", "local-member-chain", "published-contract",
    *SOURCE_CASES, "internal-wildcard-import", "forbidden-edge",
)


def java_source(root, module, package, name, body, imports=""):
    directory = root / module / "src/main/java" / package.replace(".", "/")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / f"{name}.java").write_text(
        f"package {package};\n{imports}\npublic class {name} {{\n  {body}\n}}\n",
        encoding="utf-8",
    )


def build_fixture(root, case):
    for name in INPUTS:
        dest = root / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, dest)
    if case == "forbidden-edge":
        pom = root / "kitchen/pom.xml"
        before = pom.read_text(encoding="utf-8")
        closing = "</dependencies>"
        if before.count(closing) != 1:
            raise RuntimeError("Expected one Kitchen dependencies block for the fixture")
        pom.write_text(
            before.replace(
                closing,
                """<dependency>
      <groupId>dev.kivi</groupId>
      <artifactId>wardrobe</artifactId>
      <version>${project.version}</version>
    </dependency>
  </dependencies>""",
            ),
            encoding="utf-8",
        )
        return "kitchen -> wardrobe: forbidden Maven dependency"

    # Java cannot declare both the type kivi.core.api and packages beneath that name
    # in the same build. Keep the lookalike separate from the published contracts.
    if case == "internal-api-lookalike":
        java_source(root, "core", "kivi.core", "api", "public static int marker() { return 7; }")
        java_source(root, "kitchen", "kivi.kitchen", "Use", "int value = marker();",
                    "import static kivi.core.api.marker;")
        return "kitchen forbidden Java reference to kivi.core.api.marker (declared in kivi.core)"
    if case == "local-member-chain":
        java_source(root, "kitchen", "kivi.kitchen", "Use", """
  record Internal(int value) {}
  static class Core { Internal internal = new Internal(7); }
  static class Local { Core core = new Core(); }
  Local kivi = new Local();
  int value = kivi.core.internal.value;
""")
        return None
    if case == "published-contract":
        java_source(root, "core", "kivi.core.api", "Published",
                    "public static int value() { return 1; }")
        java_source(root, "core", "kivi.core.api.nested", "PublishedChild",
                    "public static int other() { return 2; }")
        java_source(
            root, "kitchen", "kivi.kitchen", "Use",
            "int value = Published.value() + PublishedChild.other() + other()\n"
            "      + kivi.core.api.nested.PublishedChild.other();",
            "import kivi.core.api.Published;\n"
            "import kivi.core.api.nested.*;\n"
            "import static kivi.core.api.nested.PublishedChild.other;",
        )
        return None
    java_source(root, "core", "kivi.core.internal", "Hidden", "public static int value() { return 1; }")
    if case == "internal-wildcard-import":
        java_source(root, "kitchen", "kivi.kitchen", "Use", "", "import kivi.core.internal.*;")
        return "kitchen forbidden Java reference to kivi.core.internal.*"
    imports, call, reference = SOURCE_CASES[case]
    java_source(root, "kitchen", "kivi.kitchen", "Use", f"int value = {call};", imports)
    return f"kitchen forbidden Java reference to kivi.core.internal.{reference} (declared in kivi.core.internal)"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="*", metavar="CASE", help=", ".join(CASES))
    cases = parser.parse_args().cases or CASES
    for case in cases:
        if case not in CASES:
            parser.error(f"unknown fixture: {case}")
    for case in cases:
        with TemporaryDirectory(prefix=f"kivi-boundary-{case}-") as temporary:
            root = Path(temporary)
            expected = build_fixture(root, case)
            result = subprocess.run(
                ["mvn", "-B", "-ntp", "-Dit.test=ModuleBoundaryIT", "clean", "verify"],
                cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300,
            )
            if expected is None and result.returncode == 0:
                print(f"{case}: passed")
            elif expected and result.returncode != 0 and expected in result.stdout:
                print(f"{case}: rejected ({expected})")
            else:
                print(result.stdout)
                raise SystemExit(f"{case}: unexpected result (Maven exit {result.returncode})")


if __name__ == "__main__":
    main()
