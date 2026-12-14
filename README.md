# Kivi

Kivi’s goal is to give every household one shared memory that can act on its behalf. We’re starting with one shopping list everyone can update and review by voice or text.

[Vision](docs/VISION.md) · [Roadmap](docs/ROADMAP.md)

## Engineering

The current scaffold is a Maven modular monorepo with one runnable Quarkus application. **No household features, domain APIs or tables are implemented.** Independent review is pending. The [foundation spec and its PR plans](docs/specs/0001-modular-foundation/spec.md) define the work.

| Module | Scaffold responsibility | Project dependencies |
| --- | --- | --- |
| `core/` | Empty shared household foundation | None |
| `kitchen/` | Empty kitchen module | Core |
| `wardrobe/` | Empty wardrobe module | Core |
| `shopping/` | Empty shopping module | Core |
| `capture/` | Empty capture module | Core |
| `app/` | Runtime composition and configuration | All five modules |

Start with [AGENTS.md](AGENTS.md), [architecture status](ARCHITECTURE.md) and the [documentation map](docs/index.md).

## Build and run

Use Java 25 and Maven 3.9 or newer. On macOS, select Java with `export JAVA_HOME="$(/usr/libexec/java_home -v 25)"` and check `mvn --version`.

```sh
mvn -B -ntp -Dquarkus.analytics.disabled=true clean verify
java -jar app/target/quarkus-app/quarkus-run.jar
```

The package starts on `127.0.0.1:8080`; stop it with Ctrl-C. `curl -i http://127.0.0.1:8080/` should return **404**, because no route is implemented. Integration tests start and stop the actual package with `PORT` unset and with an explicit wildcard binding and assigned port. They verify only App is runnable. Keep TCP port 8080 free for the default startup test. Empty-module JAR warnings are expected.

`PORT` overrides the HTTP port. `KIVI_HTTP_HOST=0.0.0.0` explicitly enables external binding for an authorized deployment; it is not the local default. Do not expose future domain APIs before authentication and household access policy exist.

The scaffold has **no database dependency** and needs no password or Supabase account to build or run. Supabase PostgreSQL replaces the old MySQL proposal, but wiring and tables remain deferred to the Core schema work. Local `.env`, the root CA certificate and Maven outputs are Git-ignored.

## CI and deployment status

The [CI workflow](.github/workflows/ci.yml) checks PRs targeting `main` and pushes to `main`. It verifies the root Maven build, builds the image and checks for HTTP 404 on a non-default port. The [Dockerfile](Dockerfile) opts into wildcard binding; any local port publishing should bind to loopback. The [build-context allowlist](.dockerignore) admits only scaffold build inputs. Review it when adding source files.

CI does not deploy. The owner opens GitHub PRs from `dev` to `main`; only the existing Railway GitHub integration is intended to deploy successful `main` builds with Wait for CI. See [SPEC-0001 / PR-03](docs/specs/0001-modular-foundation/plans/PR-03-ci-and-deployment.md) for the pre-commit and post-merge gates. No remote CI or Railway acceptance is recorded for this preview.

## Working agreement

| Phase | What to establish |
| --- | --- |
| Propose | [Broad household need](docs/ROADMAP.md) |
| Design | [Approach and trade-offs](docs/design-docs/index.md) |
| Define | [Observable acceptance and failure cases](docs/templates/spec-template.md) |
| Plan | [Scope, tests and recovery](docs/templates/pr-plan-template.md) |
| Implement | [Reproduce a failure, fix it and refactor](docs/agent-workflows/development.md) |
| Verify | [Independent QA](docs/agent-workflows/verification.md) and [Architect review](docs/agent-workflows/review.md) |
| Deliver | [Verify the outcome and know when to recover](docs/agent-workflows/delivery.md#after-commit) |

## Local checks

With Python 3.9 or newer, run `python3 scripts/check.py` for public documentation indexes and inline local Markdown links, then `python3 -m unittest discover -s scripts -p 'test_*.py'` for script tests. Run `git diff --check HEAD` for whitespace in tracked changes. The Maven command above runs packaged startup tests and checks module boundaries. To exercise the boundary failures with temporary copies, run `python3 scripts/verify_module_boundaries.py`.

Keep private findings in the [local-only workflow](docs/agent-workflows/development.md#findings).
