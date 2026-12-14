# Codebase map

Run commands from the repository root. The scaffold has no domain source, database driver, migrations or public APIs.

| Task | Entry point |
| --- | --- |
| Build the six-module reactor | [Root POM](../../pom.xml) |
| Inspect project dependencies | [Core](../../core/pom.xml) · [Kitchen](../../kitchen/pom.xml) · [Wardrobe](../../wardrobe/pom.xml) · [Shopping](../../shopping/pom.xml) · [Capture](../../capture/pom.xml) |
| Compose and package the one runnable app | [App POM](../../app/pom.xml) |
| Set local/deployment listener | [Application configuration](../../app/src/main/resources/application.properties) |
| Verify package startup, root 404 and shutdown | [StartupIT](../../app/src/test/java/kivi/StartupIT.java) · `mvn -B -ntp -Dquarkus.analytics.disabled=true clean verify` |
| Enforce module boundaries | [ModuleBoundaryIT](../../app/src/test/java/kivi/ModuleBoundaryIT.java) · [Isolated fixtures](../../scripts/verify_module_boundaries.py) |
| Verify CI and package the container | [CI workflow](../../.github/workflows/ci.yml) · [Dockerfile](../../Dockerfile) · [Context allowlist](../../.dockerignore) |
| Check public documentation and local links | [scripts/check.py](../../scripts/check.py) |
| Identify the changes under review | [scripts/candidate.py](../../scripts/candidate.py) |

See [boundary coverage](../specs/0001-modular-foundation/plans/PR-02-module-boundaries.md#coverage-and-limits) and [deployment acceptance](../specs/0001-modular-foundation/plans/PR-03-ci-and-deployment.md#after-owner-merge-ac-4-remote-evidence-and-ac-5-acceptance). Follow scoped guidance and inspect actual callers, persistence and dependencies as features land.
