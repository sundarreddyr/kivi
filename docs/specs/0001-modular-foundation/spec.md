# SPEC-0001 — Build and run Kivi as one application

Draft · Delivery: **active** · [Module design](../../design-docs/0001-modular-monolith.md)

Developers need to build the repository from its root, run one application and know when a change crosses a module boundary.

## Scope

Repository owner · Empty scaffold, boundary checks, CI and hosted smoke-test milestone · Independent review pending

Include the root build, sibling modules, composition, dependency checks, startup tests, GitHub Actions CI and a smoke test in the owner-selected existing Railway `production` environment. Core, Kitchen, Wardrobe, Shopping and Capture begin empty. Shopping and Capture may depend only on Core; App composes all five. The owner requested architecture first, with no domain implementation. Exclude household records, domain APIs, database dependencies, migrations, schema generation, secrets in build inputs and changes to any other cloud service. A database outage must not affect this empty scaffold.

Use one containerized application, Java 25 and Quarkus 3.40.2. Local startup binds loopback by default. Deployment may explicitly opt into all-interface binding and Railway's assigned port. No success endpoint is invented: the root returns HTTP 404 because no route exists.

## Acceptance criteria

| ID | Starting state and action | Observable result | What must remain true | Independent check |
| --- | --- | --- | --- | --- |
| AC-1 | Build a clean checkout from the root | All six modules build and only App produces a runnable package | No household data or external credentials required | Inspect reactor output and packaged artifacts |
| AC-2 | Start without `PORT` or a host override, then repeat with an assigned port and explicit wildcard binding | Default `127.0.0.1:8080` and opt-in `0.0.0.0:$PORT` both return root 404 and exit gracefully on termination | Only App listens; no domain endpoints | Run and observe the two packaged modes independently |
| AC-3 | Run root Maven verify with allowed composition, then add violations in isolated copies | The allowed graph and `kivi.core.api` references pass; a prohibited Maven edge or Java import/reference fails and identifies the owning module and violation | Fixtures leave the real build untouched; this is not a runtime security boundary | Reproduce Kitchen → Wardrobe and Kitchen → Core internals (including fully qualified and static access) |
| AC-4 | Run CI on a PR targeting `main` or any push to `main` | Documentation checks, script tests, root Maven verification and container build pass; a failing check fails the workflow | No cloud token or database password required; PRs and non-main branches cannot deploy | Inspect workflow permissions, a successful run and a safe negative check outside production |
| AC-5 | Integrate an authorized, reviewed candidate onto `main` and pass CI | Railway's existing GitHub integration deploys that exact commit to the existing `kivi` service in `production`; assigned-port listener and HTTPS root 404 are verified | Wait for CI enabled; no duplicate deployment trigger, new environment, database access, paid upgrade or private uploads | Compare main commit and deployment identity, status, logs and HTTP response; inspect the CI gate without deliberately breaking production |

## Open questions and decisions

The owner selected Supabase PostgreSQL instead of MySQL. Database wiring and tables are deferred to the Core schema milestone; the prior local JDBC check is not proof of application or Railway connectivity. The owner selected the existing Railway `kivi` service in `fabulous-compassion` / `production`. Confirm Singapore region and native GitHub source/Wait for CI settings before deployment. GitHub needs no Railway deployment secret because Railway already owns the GitHub deployment integration. The branch handoff preserved the commits and original uncommitted scaffold on `dev`; local `main` was left unchanged. The owner opens every GitHub PR from `dev` into `main`. The earlier detached preview has been integrated into the original `dev` worktree with owner authorization. The owner now requests review and eventual commit of all current public files, explicitly including `.pi/settings.json` with the `openai/gpt-6.1-sol` default and the ADR reorganization (`0001-modular-monolith`, `0002-hosting-and-database`, `0003-shared-household-list`). Preserve those owner edits. The previous push request remains pending; this preparation authorizes no staging, commit, push, Docker installation, remote CI execution or cloud action.

## Delivery

The milestone is the empty scaffold, executable boundaries and CI/deployment smoke test covering AC-1–AC-5. The owner authorized review of all current public changes as one integrated batch, including the documentation-layout migration, foundation units, settings and ADR reorganization. The path limit is explicitly waived for this batch only, with no future policy waiver; no prerequisite splitting or separate packaging is required now. The three plans below remain acceptance and dependency guides within the batch, not separate commit prerequisites. Independent QA PASS and subsequent whole-candidate Architect APPROVE remain pending; actual container checks are unrun, and remote acceptance is not established. No staging, commit or push until separate explicit Architect approval or an explicit owner waiver of remaining missing checks.

| PR plan | Acceptance IDs | Base | Status |
| --- | --- | --- | --- |
| [PR-01 — Root build and application startup](plans/PR-01-root-build.md) | AC-1, AC-2 | Integrated batch on `dev` at `d62027aeaddc0e71a76a089f8a8542f19fa2a7e7` | Prepared locally; independent review pending |
| [PR-02 — Module boundaries](plans/PR-02-module-boundaries.md) | AC-3 | Same batch; depends on PR-01 build | Prepared locally; independent review pending |
| [PR-03 — CI and deployment](plans/PR-03-ci-and-deployment.md) | AC-4, AC-5 | Same batch; depends on PR-02 checks | Configuration prepared locally; actual container and remote acceptance pending |

### Historical documentation split proposal

Before the owner authorized the integrated all-files batch and one-time path-limit waiver, Dev proposed three documentation checkpoints: layout tooling/guidance, legacy plan retirement, then spec renumbering/local plans. That uncreated split is historical guidance only, not a current prerequisite. Future batches still follow the normal path budget and review gates.

### Setup

The initial scaffold used planning checkpoint `0a7b7723db6d51789c90de67b670b3d2b9c891f7`; the current batch uses `dev` at `d62027aeaddc0e71a76a089f8a8542f19fa2a7e7` and inherited tree `c790f766ca6759f352f42eb278cef78ff9a44f68`. Preserve the owner-requested certificate ignore change. Use Java 25 and Maven 3.9 or newer from the repository root. Maven fetches dependencies but needs no database or cloud credentials. Keep loopback TCP port 8080 free for the default-startup check.

Common checks: `python3 scripts/check.py`, `python3 -m unittest discover -s scripts -p 'test_*.py'`, `git diff --check` and `mvn -B -ntp -Dquarkus.analytics.disabled=true clean verify`. Expect valid links, passing script tests and a successful seven-project reactor (aggregator plus six modules). Packaged tests check loopback startup, explicit cloud binding/port, root 404, the single runnable module and graceful shutdown.

### Recovery

Dev stops on failed checks, unexpected listeners, sensitive upload inputs, an unclear target, paid-resource requests or unexpected cloud responses. Stop local test processes and restore the last verified build, or return to the planning checkpoint for the initial scaffold. Tests must clean up child processes even when assertions fail.

For a hosted smoke test, stop the failed deployment or restore the preceding known-good artifact on the selected service if one exists; never assume an older failed deployment is recoverable. Recheck status and listener and leave other services unchanged. No database rollback applies because the scaffold runs no SQL. Cloud compute usage cannot be undone; do not upgrade plans or add paid resources. Cloud recovery is planned, not rehearsed.

### Handover

- Original `dev` worktree, base `d62027aeaddc0e71a76a089f8a8542f19fa2a7e7`: integrated all-public-files batch; exact final tree and count are in the Dev handoff, outside these files.
- Owner includes settings and ADR reorganization and waives the path limit for this batch only; no prerequisite split. Foundation AC-1–AC-5 remain the milestone; household implementation stays deferred.
- See [PR-01 readiness](plans/PR-01-root-build.md#independent-review-and-readiness) for fresh local checks; actual image/container, remote CI and Railway checks are unrun in this preparation.
- QA must independently recheck the exact whole candidate; Architect can approve only after independent QA PASS. Earlier results on other trees are historical, not current approval.
- Do not stage, commit or push until separate explicit Architect approval or an explicit owner waiver of remaining missing checks; the previous push request remains pending. No install or remote/cloud actions are authorized here.
