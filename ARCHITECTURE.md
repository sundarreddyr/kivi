---
created_at: "2026-11-14T11:56:05+05:30"
created_by: "Codex"
updated_at: "2026-11-30T08:08:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# Kivi architecture

Owner: repository owner; maintained by Senior Engineer.
Status: owner-supplied household-memory vision recorded. On 2026-11-30, the owner authorized the flat `common`/`kitchen`/`wardrobe` Maven source layout and package rename below. Detailed product behavior, migrations, provider integrations and independent review remain pending. See [vision and boundaries](docs/design-docs/0001-household-memory-vision.md).

## Observed repository state
The Maven reactor has three peer modules at the repository root: `common`, `kitchen`, and `wardrobe`. Their Maven group ID is `ai.kivi`; their packages begin `ai.kivi.common`, `ai.kivi.kitchen`, and `ai.kivi.wardrobe`. The root POM currently declares Java release 21 and Quarkus 3.33.4. The owner's Java 25 preference remains a separate decision; this restructuring does not silently change the compiler release.

## Proposed architecture
- One monorepo, initially one Quarkus deployment and one MySQL database: a modular monolith, not separately deployed Kitchen/Wardrobe microservices.
- The current flat reactor uses `common/` for temporary shared persistence and cross-domain infrastructure, `kitchen/` for Kitchen, and `wardrobe/` for Wardrobe. There is intentionally no `apps/` or `modules/` nesting level: the three peer Maven artifacts already express those roles. Future `household`, `capture`, and `integrations` boundaries remain proposed, not created.
- `common` owns the existing household/user/role Hibernate mappings during this bootstrap. This is a temporary source boundary, not approval for a universal shared domain model or cross-domain table access. Kitchen and Wardrobe depend on Common but must not depend on one another's implementations, repositories, or ORM entities.
- Each current module is independently bootable in Quarkus dev mode to support local development. That does not authorize independent production deployment or change the one-deployment modular-monolith intent; no production composition/transport contract has been approved.
- Capture owns orchestration ports; provider integrations implement those ports. Backend wires command dispatch to domain application APIs, avoiding dependency cycles. Domain-specific command semantics stay inside each domain.
- Runtime: authenticated intake → transcription if needed → proposed typed command → authorized domain use case → persistence → read-back. Receipt/store evidence enters Wardrobe through its import API; model output cannot directly mutate inventory.
- A shared database has explicit table/migration ownership per module. Share stable household/user IDs, not a universal inventory model. Use in-process APIs first; durable asynchronous coordination requires an outbox and idempotency when introduced.
- Household scoping, personal wardrobe visibility, provenance, correction and uncertainty are explicit invariants. Purchase evidence is not proof that an item is still owned.

## Product and documentation boundaries
Kitchen covers kitchen observations and chore assistance; Wardrobe covers owned clothing/accessory inventory, with purchase-history reconstruction as the initial experiment. Outfit recommendations follow demonstrated inventory quality. Childcare and further domains remain future scope.

Shared rules stay in root AGENTS.md. Distinct module guidance and designs belong under indexed `docs/modules/<module>/` directories as specs establish their scope; agents explicitly load the relevant context. Do not duplicate root policy or assume documentation paths are auto-loaded.

The [household/user CRUD draft](docs/specs/0001-household-user-crud.md) remains unapproved; its no-relocation proposal must be reconciled in an approved modularization plan before moving existing entities. No source, Maven-module, database or deployment split is performed in this documentation change.

Earlier proposals are in [the archive](docs/archive/index.md) and remain historical; this vision does not reactivate them.
