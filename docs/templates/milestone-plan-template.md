# PLAN-<id> — <goal>

<Owner> · <draft / active / blocked / completed> · <spec link and acceptance IDs>

## Scope and dependencies

<What will someone be able to do? What stays out? Give the starting revision, prerequisites, working directory and setup commands for a fresh session. Link relevant contracts and source locations.>

## PR sequence

| PR record | Outcome and acceptance IDs | Base and dependencies | Expected paths and count | Checks and expected result | Risk and status |
| --- | --- | --- | --- | --- | --- |
| <link> | <one working increment> | <revision and predecessor> | <files including tests and docs> | <exact command or manual steps and observable result> | <risk and current state> |

## Rollout if applicable

<For an authorized release, who starts with which users or environment? What signal, baseline, observation window and threshold determine whether to expand, pause or recover?>

## Recovery

- **Stop** — <What triggers a stop, who acts, what is affected and what is irreversible?>
- **Restore** — <List prerequisites, rollback or forward repair steps and checks for restored behavior and preserved data. Distinguish planned from rehearsed steps. Explain any N/A.>
- **Migration if applicable** — <Specify old and new version compatibility, rollout order, backup and restore, consistency checks, partial failure and when rollback is unsafe.>

## Completion

<Link PR evidence for each acceptance ID. Resolve blockers, review documentation and identify which manual checks should move to CI, with owners and timing.>

<After release, if applicable, who compares the observed outcome with the spec’s success measure, when and what follow-up does it warrant?>

## Handover if needed

<Keep only the latest resumable context, up to five lines. Give the current revision, work in progress, blockers or unsuccessful attempts worth knowing, relevant links and the next action or command with its expected result. Point STATUS.md here.>
