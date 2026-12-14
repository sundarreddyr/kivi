# SPEC-<id> — <user outcome>

<draft / accepted / superseded> · <design link>

<In one or two sentences, who needs what, in which situation, and what should change for them?>

## Scope

Owner · <name> · Approval · <pending or owner decision link>

- **Included** — <Which user actions and observable results belong here? Give one concrete example.>
- **Excluded** — <What remains outside this change?>
- **Constraints** — <Which permissions, privacy limits or existing behavior must hold?>
- **Success** — <What observable change counts as success? For a metric, give the baseline if known, target, measurement method and time window.>

## Acceptance criteria

| ID | Starting state and action | Observable result | What must remain true | Independent check |
| --- | --- | --- | --- | --- |
| AC-1 | <given a starting state, when someone acts> | <visible outcome and resulting state> | <unaffected data or behavior> | <how QA observes it> |
| AC-2 | <given a boundary or failure, when someone tries the action> | <error, clarification or safe fallback> | <unchanged or restored state after recovery> | <how QA verifies both response and state> |

## AI evaluation if relevant

<Which acceptance IDs need repeated trials? Link representative, ambiguous and invalid [evaluation cases](../evals/index.md) with expected responses and final states. Define trials per case, how to score each outcome, the pass threshold and any unacceptable failure. When should Kivi ask a person or take no action?>

## Open questions and decisions

<What remains unresolved, who can decide and which design records explain prior choices?>

## Milestones

<Link each plan and its acceptance IDs. Follow the plan’s PR links for verification.>
