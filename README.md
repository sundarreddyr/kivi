# Kivi

Kivi’s goal is to give every household one shared memory that can act on its behalf. We’re starting with spoken grocery requests and one shared shopping list.

[Vision](docs/VISION.md) · [Roadmap](docs/ROADMAP.md)

## Engineering

No application, product specification or technology stack is active.

Start with [AGENTS.md](AGENTS.md), [architecture status](ARCHITECTURE.md) and the [documentation map](docs/index.md).

## Working agreement

| Phase | What to establish |
| --- | --- |
| Define | [Observable acceptance and failure cases](docs/templates/0001-spec-template.md) |
| Plan | [Scope, tests and recovery](docs/templates/0002-milestone-plan-template.md) |
| Implement | [Reproduce a failure, fix it and refactor](docs/agent-workflows/development.md) |
| Verify | [Independent QA](docs/agent-workflows/verification.md) and [Architect review](docs/agent-workflows/review.md) |
| Deliver | [Verify the outcome and know when to recover](docs/agent-workflows/delivery.md#after-commit) |

## Local checks

With Python 3.9 or newer, run `python3 scripts/check.py` for public documentation indexes and inline local Markdown links. Run `git diff --check HEAD` for whitespace in tracked changes. Application tests and CI are not configured.

Keep private findings in the [local-only workflow](docs/agent-workflows/development.md#findings).
