# Architecture

Owner — repository owner. The owner authorized an empty modular monorepo scaffold using Java 25, Maven and Quarkus 3.40.2. [ADR-0001](docs/design-docs/0001-modular-monolith.md) describes one deployable application and the trade-off: simple operation with coupled releases. Independent review is pending; this is not authorization for domain behavior.

- `core/` has no project dependencies. `kitchen/`, `wardrobe/`, `shopping/` and `capture/` may depend only on Core's published contracts in `kivi.core.api` and its subpackages.
- `app/` composes all five modules and is the only runnable package. Every domain module is empty.
- The owner replaced MySQL with [hosted Supabase PostgreSQL](docs/design-docs/0002-hosting-and-database.md). Database dependencies, credentials and schema are deliberately absent from this scaffold.
- Default startup binds loopback. All-interface binding is an explicit deployment opt-in. No domain endpoints exist.

Root Maven verify checks [App startup and shutdown](docs/specs/0001-modular-foundation/spec.md#acceptance-criteria) and [module boundaries](docs/specs/0001-modular-foundation/plans/PR-02-module-boundaries.md#coverage-and-limits). These are build-time checks, not runtime isolation. [CI and deployment](docs/specs/0001-modular-foundation/plans/PR-03-ci-and-deployment.md) use one container; only the existing Railway integration is intended to deploy after CI on `main`.

Keep source locations in the [codebase map](docs/codebase-map/index.md). Record lasting decisions in [design records](docs/design-docs/index.md), preserving superseded rationale and its links.
