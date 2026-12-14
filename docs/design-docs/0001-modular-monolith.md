# ADR-0001 — A modular monolith with Core household records

Repository owner · Proposed · [Roadmap](../ROADMAP.md) · [Foundation](../specs/0001-modular-foundation/spec.md) · [Households and members](../specs/0002-households-and-users/spec.md)

## Context and options

The [shared list](0003-shared-household-list.md) needs a consistent answer to “which home and who asked?” Kitchen and Wardrobe will need the same household context. A single undivided application makes accidental sharing of data access easy. Separate services add network failure modes and independent deployments before we need them.

The earlier common, kitchen and wardrobe layout in `bdc0b7e` was removed in `60b3c48`. The owner’s new direction places household records in Core. Historical code grants no implementation authority.

## Decision

Use one repository, one deployable application and one database. Keep module directories at the repository root. Core owns the household and member records. The owner authorized the empty modular scaffold, CI and a development deployment smoke test using a thin `app/` entry point, Maven, [Java 25](https://quarkus.io/blog/quarkus-3-31-released/) and [Quarkus 3.40.2](https://quarkus.io/releases/). Independent review remains pending.

Hosting and database choices, deployment limitations and evidence are recorded in [ADR-0002](0002-hosting-and-database.md).

## Design details

| Module | Responsibility | Allowed project dependencies |
| --- | --- | --- |
| `core/` | Household and member contracts, rules, APIs, tables and migrations | None |
| `kitchen/` | Future kitchen behavior, initially empty | Core’s published contracts |
| `wardrobe/` | Future wardrobe behavior, initially empty | Core’s published contracts |
| `shopping/` | Future shopping behavior, initially empty | Core’s published contracts |
| `capture/` | Future capture behavior, initially empty | Core’s published contracts |
| `app/` | Compose the five modules and supply runtime configuration | All five modules |

### Flow

Core validates a household and saves it before adding members. Each member belongs to exactly one household. A cook working in two homes has two independent records. Other modules obtain minimal household and member context through Core contracts published under `kivi.core.api`; the precise contract remains to be specified before implementation. Other Core packages are internal to Core. App composes module artifacts without accessing their internal code. Direct access to another module’s tables, persistence types or internal packages is forbidden.

### Boundaries

Member type and relationship describe a person. Neither authenticates the caller nor grants access. Until trusted identity and authorization are specified, exercise the APIs only in isolated local development and tests with synthetic data. Keep domain access disabled. Only the empty application listener may be exposed for the owner-authorized development smoke test; a root HTTP 404 proves the listener is reachable without adding an API. The owner subsequently requested empty Shopping and Capture modules. Their behavior, contracts and any dependency between them require separate reviewed specifications; no such implementation is authorized here.

### Failure and recovery

Postal lookup is deferred. Reject invalid or mismatched household references without partial changes. Deactivate records to preserve attribution. Use the milestone recovery steps for deployment or schema failures.

## Consequences

The household model stays consistent and one deployment is easy to run. All modules release together and share the impact of runtime failures. Check the dependency graph and exercise the packaged app. Reconsider the boundary if a module needs independent deployment or data isolation.
