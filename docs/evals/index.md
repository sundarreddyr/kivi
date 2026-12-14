# Evaluations

Use this directory for reusable, feature-specific scenarios and datasets that help verify AI behavior. A useful case checks what Kivi said **and** what changed in the household’s records. There is no executable evaluation suite yet.

## Where evaluations fit

Follow the existing [roadmap → design → spec → execution plan](../agent-workflows/planning.md#planning-order) sequence. Link cases to the [spec’s acceptance criteria](../templates/spec-template.md#ai-evaluation-if-relevant). Define the scoring rubric, trials per case, pass threshold and unacceptable failures in the spec. The plan identifies which checks to run.

Dev maintains the cases. [QA](../agent-workflows/verification.md) independently checks the response and resulting state against the criteria. [Architect](../agent-workflows/review.md) reviews the criteria, coverage and evidence.

## Writing a case

Use descriptive filenames without numeric prefixes. Link new sets here and give individual cases stable local IDs when needed. Include the starting state, voice or text input, expected interpretation or response, and final state. Specify what must remain unchanged.

Use synthetic or sanitized examples. Keep real household recordings and personal data out of this directory. Restricted findings and evidence stay in ignored `docs/security/` under the [findings rules](../agent-workflows/development.md#findings).

## Shared list examples

These illustrate the [proposed design](../design-docs/0001-shared-household-list.md). The [draft specs](../specs/index.md) still need acceptance criteria.

| Starting state | Input | Expected interpretation or response | Check in stored records |
| --- | --- | --- | --- |
| Two milk packets pending | Voice — “I picked up one packet.” | One packet purchased | One remains. Trace it to the request and the purchase update. |
| Milk and curd pending | Text — “Make it two.” | Ask “Milk or curd?” | Both quantities stay unchanged. Record `UNCLEAR` and why. |
| Any list, each input tried separately | Text — “xqz…” or “Thanks” | Uninterpretable or understood with no change requested | Preserve each input and reason with `UNCLEAR` or `NO_ACTION` respectively. The list stays unchanged. |

## Recording results

Rerun affected cases when inputs, models, prompts or related behavior change. Add regression cases for confirmed failures. Record the candidate, input set version, model and prompt versions, trial outcomes and observed state once in the [PR evidence](../templates/pr-review-template.md). Link to those results wherever needed.
