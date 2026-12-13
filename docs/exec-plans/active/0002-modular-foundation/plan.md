# PLAN-0002 — Modular foundation

Repository owner · Draft · [SPEC-0005](../../../specs/0005-modular-foundation.md) AC-1–AC-3

## Scope and dependencies

Start at the reviewed planning checkpoint. From the repository root, check `git status --short --branch` and `git rev-parse HEAD`. Record the exact clean base in each PR. Confirm the [toolchain](../../../design-docs/0002-modular-monolith.md) with the owner. On macOS run `export JAVA_HOME="$(/usr/libexec/java_home -v 25)"` then `mvn --version` and confirm Java 25. The initial build needs access to Maven dependencies.

## PR sequence

Each PR includes its linked evidence record, this plan, `docs/STATUS.md` and `docs/codebase-map/index.md` in the count. Run `python3 scripts/check.py` for valid indexes and links, then `mvn clean verify` for a successful reactor build. Stop at any failed check.

| PR | Scope and base | Additional expected paths | Check and risk |
| --- | --- | --- | --- |
| [PR-0006](0006-root-build.md) · Planned | AC-1, AC-2. Planning checkpoint | `pom.xml`, `{core,kitchen,wardrobe,app}/pom.xml`, `app/src/main/resources/application.properties`, `app/src/test/java/kivi/StartupIT.java`, `.gitignore`, `README.md` · 13 total | Run `java -jar app/target/quarkus-app/quarkus-run.jar`. Verify one loopback listener, then stop it. Check no other module is runnable. |
| [PR-0007](0007-module-boundaries.md) · Planned | AC-3. Reviewed PR-0006 commit | `app/pom.xml`, `app/src/test/java/kivi/{ModuleBoundaryTest,ForbiddenDependencyFixture}.java`, `ARCHITECTURE.md` · 8 total | `mvn -pl app -am verify` passes. The negative fixtures must actually detect forbidden imports and dependency edges, even while modules are empty. |

## Recovery

If composition, isolation or startup fails, Dev stops the local process and restores the last verified build, or returns to the documentation checkpoint for PR-0006. Repeat its checks and confirm no stray listener. No migration, deployment or irreversible data change applies to this build-only milestone. Recovery is planned and untested.

## Completion

Review clean-checkout results and module checks in the two PR records. At milestone close the owner and Dev review docs, blockers and CI candidates, with an owner and date for remaining manual work.
