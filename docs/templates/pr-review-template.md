# PR-<number> — <change>

<Parent spec link or authorized scope> · <acceptance IDs> · <link to delivery status in spec.md>

<Use the spec-local PR number (01, 02, etc.). Add these sections inside the PR plan itself; do not create a separate evidence file.>

## Candidate

<Base revision, changed paths and count. Include Architect agreement for a path exception. Link the PR discussion or review handoff for final evidence.>

## Verification

Dev records the tree ID and results together. If this file is under review, fill in the table in the linked discussion or handoff instead. Include material gaps, environment details and recovery results.

| Role and identity | Result | Supporting evidence |
| --- | --- | --- |
| Dev | <checks and readiness> | <commands, expected vs actual, regression and formatting checks as applicable> |
| QA | <PASS / FAIL / BLOCKED> | <independent scenarios, observations and gaps> |
| Architect | <APPROVE / REQUEST_CHANGES / BLOCKED> | <whole-PR review of Dev and QA, findings, resolutions and remaining risk> |

## Delivery

<When performed, link the commit, post-commit tests, push, CI and merge results. Include any recovery outcome.>
