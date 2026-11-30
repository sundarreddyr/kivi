---
created_at: "2026-11-22T21:36:32+05:30"
created_by: "Pi coding assistant / household-memory-architecture session"
updated_at: "2026-11-30T08:08:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# Household memory: product vision and proposed boundaries

Owner: repository owner (product direction); Senior Engineer (maintenance).
Status: owner-supplied vision recorded. The owner authorized the initial flat Maven-module restructuring on 2026-11-30; detailed feature specs, acceptance thresholds, production composition and independent review remain pending.

## Vision
Kivi is a persistent, household-scoped digital memory that reduces repetitive recording and helps people act on what they already have and do. Kitchen and Wardrobe are the first distinct domains; childcare/nanny and other chores may follow. Capture should be low-friction, but automation must not present inferred or stale information as physical truth. Shared users, households, membership and authorization support all domains.

This owner direction replaces the earlier documentation-only statement that product vision had not been supplied. It does not approve the detailed CRUD draft or reactivate archived product specs. The [existing entity spec](../specs/0001-household-user-crud.md) and its milestone remain drafts with unresolved decisions.

## Kitchen
Initial direction: household kitchen memory, inventory observations, grocery requests and later cart/order assistance. Voice or typed updates should call the same application use cases as other interfaces. Detailed language support, supported actions and purchase authorization need their own specs. Earlier [capture](../archive/specs/001-kitchen-capture.md) and [voice-to-record](../archive/specs/002-voice-to-record.md) explorations are historical references only, not accepted implementation requirements.

## Wardrobe
Goal: a usable digital inventory of clothing, shoes, innerwear and accessories already owned by Indian shoppers, with minimal manual cleanup. Household membership does not imply access to every member's personal wardrobe; sharing and visibility must be explicitly specified.

The initial experiment is to reconstruct five years of purchase history. The owner's recent-purchase Excel is a proposed prototype input; it has not been supplied or inspected in this session. Gmail receipts and retailer histories are candidate sources, initially Myntra, Amazon India, AJIO and Savana. Flipkart and Meesho are additional coverage hypotheses supplied by the owner, not integrations verified here. Import strategy may change while the ownership-inventory goal remains stable.

Desired capabilities, subject to feature specs:
- Import available photo, brand, colour, size, price, purchase date and original product link; represent missing fields honestly.
- Reconcile order confirmation, delivery, cancellation, return and exchange evidence. Distinguish purchased line items, quantities, variants and actual owned pieces: an order line is not necessarily one garment. An exchange must not erase a genuinely different replacement item.
- Deduplicate repeated imports without merging distinct purchases. Keep uncertain ownership pending review; returned pieces must not enter outfit suggestions.
- Ask “Still own this?” for older purchases; distinguish sold, donated, discarded and not currently worn from confirmed ownership. Allow correction, offline/gift photo entry and export.
- After inventory quality is demonstrated, recommend outfits from confirmed, eligible owned pieces, learn from explicit accept/skip/correction feedback, and assess prospective purchases against the wardrobe.

The import method is a testable hypothesis, not a guaranteed retailer capability. Assess authorized APIs/exports, account availability and terms before selecting each connector; do not assume login automation or scraping is available. Gmail/store access must be consented, least-privilege and revocable. Retention/deletion and permitted use of email, images and feedback require explicit decisions. No credentials or private purchase fixtures belong in Git.

The first milestone should compare the reconstructed wardrobe with a human-reviewed reference from consented history. Measure item/field accuracy, duplicate and return/exchange errors, confirmed ownership coverage, cleanup time and import failures. Set numerical acceptance thresholds before implementation; “five years imported” alone does not prove usefulness. Mirra/Acloset positioning and repeat-use value are owner hypotheses, not competitive research performed here.

## Proposed runtime and dependency boundaries
Start with a **modular monolith in one monorepo**, one Quarkus backend and one shared MySQL database. Kitchen and Wardrobe are independently developed domain modules, not initially separate deployed microservices. Extract a service only when independent scaling, failure isolation, delivery cadence or ownership justifies its operational cost.

Current source layout:

```text
common/                       temporary shared persistence/bootstrap, ai.kivi.common
kitchen/                      Kitchen module, ai.kivi.kitchen
wardrobe/                     Wardrobe module, ai.kivi.wardrobe
```

The peer directories replace the former `apps/` and `modules/` grouping because this repository currently has only these three Maven artifacts. `common` temporarily owns the existing household/user/role persistence mappings; it must not grow into an unrestricted shared-domain bucket. Household, capture, integration and a narrower shared-kernel extraction remain future, separately specified work.

Compile-time arrows mean “depends on”:

```text
kitchen, wardrobe -> common
future household -> future shared-kernel
future capture -> future shared-kernel and its own provider/command ports
future integrations -> future capture-owned provider ports, wardrobe-owned import ports
```

The future composition layer supplies routing implementations of capture's command ports and wires them to each domain's public application API. This keeps capture independent of Kitchen/Wardrobe implementations and prevents circular dependencies. Domain-specific interpretation schemas and command validation belong to their domain; a generic parser must not become a central store of all business rules. A future shared-kernel must stay small, not become a miscellaneous shared-service module.

Runtime flow: authenticated input → durable intake → speech-to-text when needed → proposed typed command → authorized domain use case → owned persistence → read-back. Email/retailer adapters deliver normalized purchase evidence to Wardrobe's import API, which performs reconciliation. Provider adapters never update domain tables directly; model output is untrusted input, not write authority. Ambiguity produces clarification rather than guessed mutations.

Kitchen and Wardrobe must not depend on one another's implementations, repositories or ORM entities. Cross-domain workflows use public application APIs through orchestration in backend, or versioned domain events. Persist cross-module asynchronous work with an outbox and idempotent consumers when introduced; no message broker is required initially. Synchronous calls can stay in-process; avoid internal HTTP solely to simulate microservices.

## Shared database, explicit ownership
One database is not one shared domain model. Each table and migration belongs to exactly one module. Domains refer to shared household/user IDs and approved policy APIs, not copied identity tables or cross-domain ORM object graphs. Module-owned repositories cannot query another domain's tables; cross-domain views need explicit read APIs/projections. Foreign keys may enforce approved identity references without granting repository access or cross-domain cascade ownership.

Follow plural snake_case tables and snake_case columns; settle physical naming/schema conventions in the migration spec. Use household scoping, explicit personal visibility, authorization at use-case entry, provenance, idempotent import/command handling and correction history. Inventory is a supported view of observations, not omniscient knowledge of a home. Retention and correction policy need not require full event sourcing.

## Documentation and agent context
Keep one root AGENTS.md for shared rules. Under the existing repository convention, use docs/modules/household/, docs/modules/kitchen/, docs/modules/wardrobe/, docs/modules/capture/ and docs/modules/integrations/ for distinct indexed documentation, scoped agent guidance, domain terminology, contracts and eval fixtures. Create these as their specs establish implementation scope; do not duplicate policies or put a second docs tree beside each source module now.

Agents load root rules plus only relevant module guidance, then inspect callers and shared contracts as needed. Separate task sessions/worktrees are appropriate for parallel Kitchen/Wardrobe work; coordinate household contracts, migrations and reactor edits. Independent QA and Advisor remain separate review roles, not the implementer's claimed approvals. Module context isolation is an explicit loading workflow, not an assumption that arbitrary docs load automatically.

If independent repositories are extracted later, move the corresponding docs with the service and link shared policy; do not maintain divergent copies. Domain-focused evaluators should separately assess speech transcription, command interpretation, retailer reconciliation and outfit eligibility so failures can be located.

## Safe next steps and change record
1. Record the owner-approved source relocation in SPEC-0001 and its plan; retain the block on unapproved CRUD, migration and provider behavior.
2. Specify the production composition boundary and any future Household extraction before adding cross-module behavior. Keep Kitchen and Wardrobe independently bootable during local development.
3. Define the Wardrobe inventory/import experiment with representative consented fixtures, source feasibility, privacy decisions, ownership transitions and numerical acceptance thresholds. Keep outfit recommendations downstream of inventory quality.

Documentation scope: this record, root architecture/README/authorization, and documentation/design navigation only. Observed base: main at a614663b7c80648c9ac0609944347a3859b10428 with substantial pre-existing unstaged implementation and planning edits; those edits are preserved. No source move, schema change, external integration, Excel inspection, commit or push is performed. Runtime red/green and migration recovery are not applicable to this documentation-only change. Independent QA/Advisor are unavailable in this session and remain pending; no approval is claimed. Local documentation checks are reported separately in the session response.
