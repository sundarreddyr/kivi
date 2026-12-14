# Product specifications

The [shared household list](../design-docs/0003-shared-household-list.md) depends on the [modular foundation](../design-docs/0001-modular-monolith.md). All specs are drafts. See [current status](../STATUS.md) for the next action.

1. [Build and run Kivi as one application](0001-modular-foundation/spec.md)
2. [Household and user management](0002-households-and-users/spec.md)
3. [Decode and store voice and text](0003-input-decoding-and-storage/spec.md)
4. [Retrieve the list and its history](0004-list-and-history-retrieval/spec.md)
5. [Consolidate requests and track each item](0005-list-consolidation/spec.md)

## Structure and numbering

- Each spec lives at `docs/specs/<spec-id>-<name>/spec.md`. Use the [spec template](../templates/spec-template.md) for requirements, owner approval, delivery status and an ordered table of PR plans.
- Put one [PR plan](../templates/pr-plan-template.md) per file in that spec’s `plans/` directory: `PR-<number>-<name>.md` (for example, `PR-01-schema.md`). Keep scope, dependencies, paths, checks, recovery and subsequent review/delivery evidence in that same file. Create `plans/` only when there is work to plan.
- Keep active/completed status in `spec.md`, including each PR’s progress. Update it in place; do not move files into status folders or duplicate status in indexes. There is no separate milestone-plan layer. A milestone, when useful, is an outcome described in the spec’s delivery section.
- In the one-time owner migration, Foundation moved from fifth to first and the former first four specs shifted up one. Local PR IDs did not change; earlier records remain in Git history. The owner subsequently authorized one ADR renumber: modular monolith to 0001, hosting and database to 0002, shared list to 0003.
- Spec IDs follow a repository-wide four-digit sequence (`0001`, `0002`, etc.). PR plan numbers are local to each spec: start at `PR-01` in each `plans/` directory, then `PR-02`, `PR-03`, and so on, padded to at least two digits. In either sequence, allocate the highest already assigned number plus one, including reserved plans and concurrent work. After these owner-requested migrations, never fill gaps, renumber existing records or reuse IDs without owner authorization.
- Within a spec, use the local PR ID. Outside it or for cross-spec dependencies, qualify the ID with its parent spec (for example, `SPEC-0001 / PR-01`) and link directly to the plan so repeated local numbers are unambiguous.
- `spec.md` is its directory’s entry point and its delivery table indexes `plans/`. Neither directory needs a duplicate `index.md`. This index lists specs, not their progress.

Follow the [planning workflow](../agent-workflows/planning.md) before implementation.
