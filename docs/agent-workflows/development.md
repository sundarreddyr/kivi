# Development

Dev owns the authorized change and unit tests. Verify scope, dependencies, baseline, available checks and [path budget](planning.md#split-the-work). Trace affected callers, tests and contracts. Preserve unrelated work.

1. **Red** — Write a failing test for the behavior. For a bug, reproduce the defect. Record the expected and actual failure.
2. **Green** — Implement the smallest complete change. Record the passing test.
3. **Refactor** — Improve clarity and rerun relevant checks. Preserve independent QA expectations. For non-executable changes explain why structural checks suffice.
4. Update affected docs, indexes and contracts. Give QA the [candidate identity](delivery.md#candidate-identity), results, risks and recovery notes.

## Coding conventions

Follow [engineering practices](engineering-practices.md) for code quality, Java and SQL conventions, and PR preparation.

## API contracts

Every API change updates `openapi.yaml` and `postman_collection.json` in the same PR. The first applicable spec chooses paths, contract authority and generation strategy. Preserve independent assertions. Compare routes, methods, payloads, statuses, errors, permissions, pagination, idempotency and examples manually. Document breaking changes and recovery. Exclude credentials and real user data.

## Findings

Check for duplicates. Record unrelated bugs and debt individually with the [finding template](../templates/0005-finding-template.md) in [bugs](../findings/bugs/index.md) or [tech debt](../findings/tech-debt/index.md). Replan before expanding scope.

Keep security findings, identifiers, evidence, metadata and handovers exclusively in ignored `docs/security/`. Never force-add, unignore, upload, publish or copy them elsewhere. Public closure requires explicit owner approval and sanitization. Serious issues affecting acceptance block dependent work. Follow the [pre-commit checks](delivery.md#before-commit).
