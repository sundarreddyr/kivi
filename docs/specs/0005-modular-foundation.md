# SPEC-0005 — Build and run Kivi as one application

Draft · [Module design](../design-docs/0002-modular-monolith.md)

Developers need to build the repository from its root, run one application locally and know when a change crosses a module boundary.

## Scope

Repository owner · Approval pending

Include the root build, sibling modules, composition, dependency checks and a local startup check. Kitchen and Wardrobe begin empty. Domain records, APIs, additional modules and releases stay outside this milestone. Success means a clean checkout builds and starts one application and the checks catch a prohibited dependency.

## Acceptance criteria

| ID | Starting state and action | Observable result | What must remain true | Independent check |
| --- | --- | --- | --- | --- |
| AC-1 | Build a clean checkout from the root | All four modules build and only App produces a runnable package | No household data or external credentials required | Inspect reactor output and packaged artifacts |
| AC-2 | Start the package locally and stop it | One process starts on loopback and exits cleanly | No public domain APIs or simulated kitchen and wardrobe features | Check the listener, startup and shutdown in a separate session |
| AC-3 | Check the allowed graph, then test a prohibited edge or internal import in a fixture | Normal graph passes and each violation fails with the modules identified | The fixture leaves the real build untouched | Reproduce with Kitchen depending on Wardrobe and accessing Core internals |

## Open questions and decisions

Confirm the proposed runtime, module names and composition in the design. Database configuration arrives with the Core schema.

## Milestones

[PLAN-0002 — Modular foundation](../exec-plans/active/0002-modular-foundation/plan.md) covers AC-1 through AC-3.
