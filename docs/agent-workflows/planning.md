# Planning

Architect proposes a read-only plan. The owner sets product scope and resolves open decisions. Dev records the authorized plan. A proposal alone never authorizes implementation.

## Planning order

The [vision](../VISION.md) sets long-term direction. Start new work on the roadmap. Use the [template guide](../templates/index.md) to choose the record and its location.

Follow these stages in order for every idea or change. Update existing records where they already cover the work. Link each record to the preceding stage and fill any missing stage before advancing.

1. [Roadmap](../ROADMAP.md) — State the broad household need. Keep the entire roadmap to at most two lines of prose and five bullets.
2. [Design](../design-docs/index.md) — Link the roadmap idea and explain the proposed approach, alternatives and trade-offs.
3. [Spec](../specs/index.md) — Link the design. Start with a short description, then define scope and observable outcomes with the owner.
4. [Execution plan](../exec-plans/index.md) — Link the spec and its acceptance criteria to the milestone, delivery sequence and recovery steps.

## Define the outcome

Use the [spec template](../templates/spec-template.md) for owner-defined work in [specs](../specs/index.md). State the problem, examples, scope, exclusions, constraints, open questions and linked milestones. Give each acceptance criterion an ID, starting state, action, observable success and failure, invariants and independent check.

## Split the work

One [plan](../templates/milestone-plan-template.md) covers one milestone. Trace callers and dependencies using the [codebase map](../codebase-map/index.md). For each workable PR, list its base, dependency order, expected paths, acceptance IDs, test commands, expected results, risks and evidence locations. Keep each intermediate state working with its own tests.

Count every changed path against the intended base, including tests, docs, generated files and deletions. Count a rename once. Allow 20 normally. For 21–25, record why one coherent unit needs them and obtain Architect agreement. Split larger changes. Only the initial repository commit is exempt.

## Recovery

Specify stop conditions, responsible actor, affected scope, prerequisites, irreversible effects, rollback or forward repair and checks for restored behavior and preserved data. For migrations address rollout order, old/new compatibility, backup and restore, partial failure and unsafe rollback. Distinguish planned steps from rehearsed ones. Explain each N/A. Destructive drills and production actions require authorization.

## What to record

Keep requirements and owner approval in the spec, sequence and recovery in the milestone, and verification in the PR record. Link between them. Use [design records](../design-docs/index.md) for lasting choices. Preserve decisions and their rationale when replacing them.

At milestone review, the owner and Dev check whether guidance is current and which manual checks should move into CI. Agree on responsibility and timing for remaining work. Update [status](../STATUS.md) when the next action changes.

## Record names

Use descriptive, unnumbered filenames for [workflow guides](index.md#maintaining-these-guides), [templates](../templates/index.md) and [references](../references/index.md). Preserve fixed entry names and archive names.

Four-digit IDs give records a stable identity within each category regardless of workflow order. Use separate sequences for specs (`SPEC`), design decisions (`ADR`), milestones (`PLAN`), PR records (`PR`), bugs (`BUG`) and debt (`DEBT`). Prefix module-local IDs. Use `0001-short-name.md` for numbered files.
Local security records retain their separate `SECURITY` sequence and [existing handling rules](development.md#findings).

The owner authorized a one-time reset for the current pre-implementation spec and design drafts. Earlier records remain in Git history. Check the new sequences and concurrent work before allocating the next unused ID in each category. Keep assigned IDs stable and never reuse them.

Keep an index, `plan.md` and numbered [PR records](../templates/pr-review-template.md) under `docs/exec-plans/active/<id>-<milestone>/`. Use the plan’s handover section when needed. On completion, move the directory to `completed/` and update links.
