# PR-01 — Root build and application startup

[SPEC-0001](../spec.md) AC-1, AC-2 · [Delivery status](../spec.md#delivery)

## Candidate

Current delivery base: `dev` at `d62027aeaddc0e71a76a089f8a8542f19fa2a7e7` in the original worktree, as part of the owner-authorized [integrated all-public-files batch](../spec.md#delivery). The earlier reviewed-documentation-prerequisite packaging proposal is historical; no split is required now. The historical scaffold used `0a7b7723db6d51789c90de67b670b3d2b9c891f7`; the implementing session counted 20 paths before the documentation-layout cleanup. Reuse that scaffold and add a packaged regression for startup without `PORT`, not just a random supplied port. The owner added empty Shopping and Capture modules alongside Core, Kitchen and Wardrobe. Only App is runnable; App includes all five module JARs. No domain classes, routes, database dependencies, credentials, migrations or tables are added.

The existing owner-requested root-certificate ignore is preserved and included with Maven output ignores. Design/spec/plan updates record the owner's PostgreSQL replacement and expanded scope, not independent approval. The final exact candidate tree and changed-path list belong in the review handover, outside these self-referential files.

## Scope, paths and checks

Historical separate-unit estimate (not the integrated batch count). Expected scaffold paths: `pom.xml`, `{core,kitchen,wardrobe,shopping,capture,app}/pom.xml`, `app/src/main/resources/application.properties`, `app/src/test/java/kivi/StartupIT.java`, `.gitignore`, `README.md`, `ARCHITECTURE.md`, `docs/specs/0001-modular-foundation/spec.md`, this PR plan, `docs/STATUS.md` and `docs/codebase-map/index.md` — 16 expected paths against the reviewed documentation baseline (which carries Roadmap and ADR changes). The current batch includes the full documentation migration, settings and ADR reorganization; its exact whole-tree path list and count are in the Dev handoff. The owner waived the path limit for this batch only.

Use the [spec’s setup and common checks](../spec.md#setup). Build and test all six modules without a database or domain behavior. Follow the [shared recovery steps](../spec.md#recovery).

## Historical scaffold verification

Performed by the earlier implementing Dev session; these are not results for the current preview or independent QA.

- **Red:** the new packaged startup test failed because Quarkus's production default listened on `0.0.0.0`, not the required loopback address. Command: `mvn -B -ntp -Dquarkus.analytics.disabled=true -Dit.test=StartupIT#packagedApplicationStartsOnLoopbackAndStopsCleanly verify`. The assertion identified the wrong listener and cleanup terminated the process. The initial pre-scaffold Maven invocation also failed because no root POM existed.
- **Green/refactor:** configured `quarkus.http.host=${KIVI_HTTP_HOST:127.0.0.1}` and `quarkus.http.port=${PORT:8080}`. Added packaging assertions for all five domain JARs and explicit cloud-binding coverage. `mvn -B -ntp -Dquarkus.analytics.disabled=true clean verify` passes all seven reactor projects and both integration tests, with zero failures/errors. Each test runs the actual package outside the repository, checks root HTTP 404, stops the process and checks graceful shutdown. Empty-module JAR warnings are intentional.
- **Clean source:** copied only the seven POMs, App properties and startup test into a temporary directory, excluding local secrets, CA and all generated outputs. The same clean Maven verification passes both tests. This is a clean source snapshot, not a post-commit checkout.
- **Structure:** a separate XML check confirmed Core has no project dependency, the four other domain modules depend only on Core, and App depends on all five. This is not executable architectural regression coverage; [PR-02](PR-02-module-boundaries.md) remains required.
- **Documentation/scripts:** `python3 scripts/check.py` passes (55 public documents); `python3 -m unittest discover -s scripts -p 'test_*.py'` passes all four tests; `git diff --check` passes.
- **Local hygiene:** `.env`, `prod-ca-2021.crt`, module `target/` output and `docs/security/` are ignored. No private security records are tracked. No database connection is attempted by this scaffold.
- **Toolchain/style:** Oracle GraalVM Java 25.0.4, Maven 3.10.1, Quarkus 3.40.2 and BOM-managed JUnit 6.1.3. google-java-format is unavailable; explicit imports, naming, braces, two-space indentation and 100-column Java lines were checked manually, with an automated line-length check. No formatter result is claimed.

## Preview Dev verification

- In a temporary source copy, changing the fallback to 8081 made the no-`PORT` startup regression fail on the logged `127.0.0.1:8081` listener. No server configuration change was needed in the preview: the inherited 8080 default was already correct.
- Root `mvn -B -ntp -Dquarkus.analytics.disabled=true clean verify` built the aggregator and all six modules. Both `StartupIT` tests passed: one runnable App with all five non-runnable module JARs, root 404 at the actual no-`PORT` loopback 8080 default and at the assigned port with wildcard binding, and graceful termination with cleanup.

## Independent review and readiness

Independent QA PASS and Architect APPROVE are pending for the current whole candidate. Give the same final base/tree to QA for recheck, then to Architect only after QA PASS. No separate packaging is required under the owner's one-time batch waiver. Do not stage, commit or push until separate explicit Architect approval or an explicit owner waiver of remaining missing checks.

Fresh Dev readiness in the original `dev` worktree: documentation indexes/local links passed (49 public documents), all eight script tests passed, and root `mvn -B -ntp -Dquarkus.analytics.disabled=true clean verify` passed all seven reactor projects and four integration tests (two startup, two boundary). All eight isolated architectural fixtures passed their positive/negative expectations. These are Dev results, not independent verification. Final style, hygiene and exact candidate results are in the Dev handoff.

Docker, Podman, nerdctl and Colima commands are unavailable; no actual image build or container smoke was run. No installation, remote CI or cloud action was attempted. AC-4 container/remote evidence and AC-5 acceptance remain missing; local Java success does not close them.

No API artifact changes apply because there are no implemented API routes. Root 404 is the framework's absence-of-route response, not a health API. Build recovery and normal shutdown were exercised by the integration tests; cloud recovery was not.

## Delivery and follow-up

The earlier Dev session inspected the existing Railway service read-only; its environment was named `production`. This preview did not inspect or change cloud configuration and did not stage, commit, push, run remote CI, build a Docker image or deploy.

Follow the [spec’s delivery sequence](../spec.md#delivery) for boundaries and CI/deployment. Database wiring and schema remain deferred to the household spec.
