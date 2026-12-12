# Planning

Architect proposes a read-only plan. The owner sets product scope and resolves open decisions. Dev records the authorized plan. A proposal alone never authorizes implementation.

## Define the outcome

Use the [spec template](../templates/0001-spec-template.md) for owner-defined work in [specs](../specs/index.md). State the problem, examples, scope, exclusions, constraints, open questions and linked milestones. Give each acceptance criterion an ID, starting state, action, observable success and failure, invariants and independent check.

## Split the work

One [plan](../templates/0002-milestone-plan-template.md) covers one milestone. Trace callers and dependencies using the [codebase map](../codebase-map/index.md). For each workable PR, list its base, dependency order, expected paths, acceptance IDs, test commands, expected results, risks and evidence locations. Keep each intermediate state working with its own tests.

Count every changed path against the intended base, including tests, docs, generated files and deletions. Count a rename once. Allow 20 normally. For 21–25, record why one coherent unit needs them and obtain Architect agreement. Split larger changes. Only the initial repository commit is exempt.

## Recovery

Specify stop conditions, responsible actor, affected scope, prerequisites, irreversible effects, rollback or forward repair and checks for restored behavior and preserved data. For migrations address rollout order, old/new compatibility, backup and restore, partial failure and unsafe rollback. Distinguish planned steps from rehearsed ones. Explain each N/A. Destructive drills and production actions require authorization.

## What to record

Keep requirements and owner approval in the spec, sequence and recovery in the milestone, and verification in the PR record. Link between them. Use [design records](../design-docs/index.md) for lasting choices. Preserve decisions and their rationale when replacing them.

At milestone review, the owner and Dev check whether guidance is current and which manual checks should move into CI. Agree on responsibility and timing for remaining work. Update [status](../STATUS.md) when the next action changes.

## Record names

Check history and concurrent work before allocating the next unused four-digit ID per category (for example, `SPEC-0001`). Categories include `SPEC`, `PLAN`, `ADR`, `BUG`, `DEBT`, and local `SECURITY`. Prefix module-local IDs. Never renumber or reuse IDs. Use `0001-short-name.md` for numbered records. Preserve fixed entry names and archive names. [Workflow guides](index.md#maintaining-these-guides) are unnumbered.

Keep an index, `plan.md` and numbered [PR records](../templates/0006-pr-review-template.md) under `docs/exec-plans/active/<id>-<milestone>/`. Use the plan’s handover section when needed. On completion, move the directory to `completed/` and update links.
