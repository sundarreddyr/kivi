# Delivery

Dev owns the PR plan in the parent spec’s `plans/` directory and adds [review and delivery evidence](../templates/pr-review-template.md) to that same file. Record meaningful results once, with the responsible reviewer and evidence. Confirm permission and remote state before committing, pushing or merging.

## Candidate identity

Run `python3 scripts/candidate.py <base>` from the repository root using the intended base revision. The default is `HEAD`. The command prints the base, Git tree ID and changed paths for the entire working tree, including non-ignored new files, edits, deletions and renames. It uses temporary Git storage and leaves the real index untouched.

Check the path list against the planned PR. If unrelated changes are present, isolate the intended work before review. Dev, QA and Architect must use the same base and tree. Rerun after edits, including QA changes. Refresh affected checks and reviews when the candidate, dependencies or environment change.

## Before commit

- Dev and Architect check readiness against the [path budget](planning.md#split-the-work), scope, contracts, recovery, relevant tests, documentation and resolved review findings. State material gaps. Manual checks apply until CI covers them.
- Confirm `git check-ignore docs/security/index.md` succeeds and `git ls-files -- docs/security` returns nothing. Stop and involve the owner if private material is tracked.
- Require independent QA PASS and whole-PR Architect APPROVE. Dev records both returned verdicts with their evidence. If the PR record is part of the change, put the final tree ID and verdicts in the linked PR discussion or review handoff so the reviewed files stay unchanged.
- Once staging is authorized, verify the index matches the approved tree with the same candidate command. Recheck the base and tree immediately before commit.

## After commit

Verify the committed tree against the reviewed ID with `git rev-parse HEAD^{tree}`. Run full integration and regression suites on a clean checkout of that commit while suites are small. Report unavailable checks and any extra inputs. Stop on failure and recover or fix before proceeding.

Link the commit and test results. Run remote CI on every push once configured. Verify the exact merge candidate against its current base and check expected outcomes after merge. Follow [recovery steps](planning.md#recovery) if needed.

Keep `main` and `dev` permanent. Use lowercase `<type>/<short-description>` for temporary branches, such as `feat/search`. Delete temporary branches after merge when no longer needed.

## Session handover

Start at [status](../STATUS.md). When someone must resume unfinished work, update the parent `spec.md` handover and link the current PR plan. Before a spec exists, use the relevant design section. Point status to that record.

Keep it to five lines covering the revision and pending scope, progress, decision or evidence links, blockers and next action. Include unsuccessful attempts only if they affect the next step. Skip action histories, session timestamps and separate log files. Report routine edits and checks in the final response.

Checkpoint near 60% measured context and hand over before 70%. Without telemetry, use natural work boundaries and label any estimate. Recheck state on resumption.
