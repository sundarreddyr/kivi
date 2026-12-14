# ADR-0002 — A modular monolith with Core household records

Repository owner · Proposed · [Roadmap](../ROADMAP.md) · [Foundation](../specs/0005-modular-foundation.md) · [Households and members](../specs/0001-households-and-users.md)

## Context and options

The [shared list](0001-shared-household-list.md) needs a consistent answer to “which home and who asked?” Kitchen and Wardrobe will need the same household context. A single undivided application makes accidental sharing of data access easy. Separate services add network failure modes and independent deployments before we need them.

The earlier common, kitchen and wardrobe layout in `bdc0b7e` was removed in `60b3c48`. The owner’s new direction places household records in Core. Historical code grants no implementation authority.

## Decision

Use one repository, one deployable application and one database. Keep module directories at the repository root. Core owns the household and member records. Propose a thin `app/` entry point and a Maven reactor using [Java 25](https://quarkus.io/blog/quarkus-3-31-released/), [Quarkus 3.40.2](https://quarkus.io/releases/) and MySQL 8.4. Owner approval and a local build proving compatibility are pending.

## Design details

| Module | Responsibility | Allowed project dependencies |
| --- | --- | --- |
| `core/` | Household and member contracts, rules, APIs, tables and migrations | None |
| `kitchen/` | Future kitchen behavior, initially empty | Core’s published contracts |
| `wardrobe/` | Future wardrobe behavior, initially empty | Core’s published contracts |
| `app/` | Compose the three modules and supply runtime configuration | All three modules |

### Flow

Core validates a household and saves it before adding members. Each member belongs to exactly one household. A cook working in two homes has two independent records. Other modules obtain household context through Core contracts. Direct access to another module’s tables, persistence types or internal packages is forbidden.

### Boundaries

Member type and relationship describe a person. Neither authenticates the caller nor grants access. Until trusted identity and authorization are specified, exercise the APIs only in isolated local development and tests with synthetic data. Keep external access disabled. A shopping module requires a separate owner decision.

### Failure and recovery

Validate postal results before a write transaction. Reject invalid or mismatched household references without partial changes. Deactivate records to preserve attribution. Use the milestone recovery steps for deployment or schema failures.

## Consequences

The household model stays consistent and one deployment is easy to run. All modules release together and share the impact of runtime failures. Check the dependency graph and exercise the packaged app. Reconsider the boundary if a module needs independent deployment or data isolation.
