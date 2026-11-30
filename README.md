---
created_at: "2026-11-14T11:56:05+05:30"
created_by: "Codex"
updated_at: "2026-11-30T08:18:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# Kivi

Kivi is a persistent household memory and chore-assistance project, starting with Kitchen and Wardrobe. Shared households, users and permissions support distinct domains; future domains may include childcare. Wardrobe aims to reconstruct a usable inventory of owned clothing and accessories with minimal cleanup, initially testing purchase-history imports before outfit assistance.

The [vision and proposed boundaries](docs/design-docs/0001-household-memory-vision.md) describe a modular monorepo with one initial Quarkus deployment and a shared, explicitly module-owned database. The owner has authorized the initial flat Maven source split: `common/`, `kitchen/`, and `wardrobe/`, with `ai.kivi` coordinates. This does not approve a production service split or verified retailer integration.

Start with [AGENTS.md](AGENTS.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [documentation navigation](docs/index.md). Product specifications live in [specs/](docs/specs/index.md); the household/user CRUD spec is drafted, not approved for implementation.

Run `python3 scripts/check.py` for the XML/module/link check. Documentation validation is recorded in [setup audit](docs/governance/0003-documentation-setup-audit.md). Runtime tests and CI are not introduced by the source restructure.

## Local-only security records
The `docs/security/` directory is intentionally excluded by `.gitignore`. It holds sensitive findings and evidence only on this machine. Do not force-add it or copy its contents into public artifacts. Git ignore does not protect tracked history or stop explicit force-adds; inspect tracked paths before committing.

[Archived drafts](docs/archive/index.md) preserve previous work but do not define active requirements.

## Local startup

Build and direct dev-mode launch commands for Common, Kitchen and Wardrobe are documented in [local development](docs/development/0001-local-startup.md).
