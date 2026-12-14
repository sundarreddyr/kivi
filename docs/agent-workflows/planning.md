# Planning

Architect proposes a read-only plan. The owner sets product scope and resolves open decisions. Dev records the authorized plan. A proposal alone never authorizes implementation.

## Planning order

The [vision](../VISION.md) sets long-term direction. Start new work on the roadmap. Use the [template guide](../templates/index.md) to choose the record and its location.

Follow these stages in order for every idea or change. Update existing records where they already cover the work. Link each record to the preceding stage and fill any missing stage before advancing.

1. [Roadmap](../ROADMAP.md) — State the broad household need. Keep the entire roadmap to at most two lines of prose and five bullets.
2. [Design](../design-docs/index.md) — Link the roadmap idea and explain the proposed approach, alternatives and trade-offs.
3. [Spec](../specs/index.md) — Link the design. Start with a short description, then define scope and observable outcomes with the owner.
4. [PR plans](../specs/index.md#structure-and-numbering) — Split the spec into one file per PR in its `plans/` directory. Link each plan to acceptance criteria, dependencies, checks and recovery. Keep the delivery sequence and active/completed status in `spec.md`.

## Define the outcome

Use the [spec template](../templates/spec-template.md) for owner-defined work in [specs](../specs/index.md). State the problem, examples, scope, exclusions, constraints, open questions and linked milestones. Give each acceptance criterion an ID, starting state, action, observable success and failure, invariants and independent check.

## Split the work

One [plan](../templates/pr-plan-template.md) covers one workable PR. Trace callers and dependencies using the [codebase map](../codebase-map/index.md). List its base, dependency order, expected paths, acceptance IDs, test commands, expected results, risks and recovery. Add evidence to that same file as work proceeds. Keep each intermediate state working with its own tests.

Count every changed path against the intended base, including tests, docs, generated files and deletions. Count a rename once. Allow 20 normally. For 21–25, record why one coherent unit needs them and obtain Architect agreement. Split larger changes. Only the initial repository commit is exempt.

## Recovery

Specify stop conditions, responsible actor, affected scope, prerequisites, irreversible effects, rollback or forward repair and checks for restored behavior and preserved data. For migrations address rollout order, old/new compatibility, backup and restore, partial failure and unsafe rollback. Distinguish planned steps from rehearsed ones. Explain each N/A. Destructive drills and production actions require authorization.

## What to record

Keep requirements, owner approval, milestone outcomes, delivery sequence and active/completed status in `spec.md`. Keep each PR’s scope, checks, recovery and verification in its `plans/` file. Shared setup or recovery may live once in the spec and be linked from the PR plans. Do not maintain separate milestone files, evidence files or progress indexes. Use [design records](../design-docs/index.md) for lasting choices. Preserve decisions and their rationale when replacing them.

At milestone review, the owner and Dev check whether guidance is current and which manual checks should move into CI. Agree on responsibility and timing for remaining work. Update [status](../STATUS.md) when the next action changes.

## Record names

Use descriptive, unnumbered filenames for [workflow guides](index.md#maintaining-these-guides), [templates](../templates/index.md) and [references](../references/index.md). Preserve fixed entry names and archive names.

Use separate four-digit sequences for specs (`SPEC`), design decisions (`ADR`), bugs (`BUG`) and debt (`DEBT`). Prefix module-local IDs. Use `0001-short-name.md` for numbered files, except PR plans: each spec has its own sequence starting at `PR-01`, with filenames such as `PR-01-schema.md`, `PR-02-household-api.md`.
Local security records retain their separate `SECURITY` sequence and [existing handling rules](development.md#findings).

The owner authorized an earlier reset for pre-implementation spec/design drafts and the migration of PR plans to per-spec numbering. The owner subsequently authorized the one-time ADR renumber recorded in the [design index](../design-docs/index.md); these exceptions do not authorize future resets. Preserve earlier records in Git history. Allocate each new ID as the highest assigned number in its sequence plus one, checking reserved and concurrent work. Keep assigned IDs stable; never fill gaps, renumber or reuse them.

Use `docs/specs/<spec-id>-<name>/spec.md` and `plans/PR-<number>-<name>.md` according to the [spec layout and numbering rules](../specs/index.md#structure-and-numbering). PR numbers start at `01` independently for each spec. Qualify cross-spec PR references with the parent spec ID and a direct plan link.
