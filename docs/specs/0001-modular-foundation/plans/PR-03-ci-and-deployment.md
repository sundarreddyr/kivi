# PR-03 — CI and deployment

[SPEC-0001](../spec.md) AC-4, AC-5 · [Delivery status and predecessor](../spec.md#delivery)

## Scope and base

Current delivery is the [owner-authorized integrated batch](../spec.md#delivery) on original `dev` at `d62027aeaddc0e71a76a089f8a8542f19fa2a7e7`. The earlier separate [PR-02](PR-02-module-boundaries.md) commit prerequisite is historical; its checks remain a dependency within the batch. Add documentation/script checks, root Maven verification and container build/startup to GitHub Actions for PRs targeting `main` and pushes to `main`. Use read-only permissions and pinned actions. No cloud token, database credential, upload or deployment job.

## Expected paths

Historical separate-unit estimate, not the current batch count: `.github/workflows/ci.yml`, `Dockerfile`, `.dockerignore`, `README.md`, `ARCHITECTURE.md`, `docs/codebase-map/index.md`, `docs/STATUS.md`, `docs/specs/0001-modular-foundation/spec.md` and this plan — 9 paths against PR-02. No Railway config file unless separately needed and reviewed. Use the whole-batch candidate count in the Dev handoff; the path-limit waiver applies only to this batch. See [fresh Dev readiness and pending gates](PR-01-root-build.md#independent-review-and-readiness). Actual image build/container smoke remain unrun; no remote CI or cloud action is authorized by this preparation.

## Before commit (AC-4 implementation)

Run [common checks](../spec.md#setup), inspect trigger/permissions and verify action pins against upstream refs. With Docker available, run `docker build -t kivi:ci .` and the workflow smoke step using the built image. Verify failure propagation in a safe isolated check, never by pushing a broken production commit. Remote workflow execution is not a prerequisite that Dev can claim from static inspection.

## Preview Dev verification

- The workflow's `actions/checkout` v6.0.2 and `actions/setup-java` v5.2.0 pins matched the upstream tag refs and GitHub commit objects. Docker Hub returned manifests for both pinned base images.
- Documentation indexes/links, eight script unit tests, root Maven verification, workflow YAML and shell syntax passed locally. With mocked Docker/curl calls, the smoke shell accepted 404, rejected 200 and invoked cleanup in both cases. The Maven package command also passed on a temporary copy of exactly the allowlisted inputs.
- Docker/Podman were unavailable. No actual image build, container smoke test, GitHub Actions job or Railway acceptance was run for the preview.

## After owner merge (AC-4 remote evidence and AC-5 acceptance)

With separate authorization, confirm the existing Railway `kivi` service in `fabulous-compassion` / `production` uses the GitHub repository's `main` branch, Dockerfile build and Wait for CI. Confirm the intended Singapore region, assigned `PORT` and existing domain. Confirm PR environments and other branch-based or duplicate triggers are not enabled: PRs and non-main branch pushes must not deploy. Do not add a service, deployment trigger or GitHub-held Railway token. If configuration differs, stop and ask the owner; do not change it during preview.

The owner opens the GitHub PR from `dev` into `main`. After authorized integration, require green CI for the exact `main` commit. Compare that commit with the Railway deployment identity, then check deployment status, the assigned-port listener in the logs and HTTPS `GET /` returning 404. Inspect Wait for CI and any already available failure evidence; do not deliberately fail a production push. A successful local image or historic direct smoke is not AC-5 evidence. Follow [shared recovery](../spec.md#recovery) if CI, identity or smoke checks fail.
