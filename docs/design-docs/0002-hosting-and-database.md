# ADR-0002 — Hosting and database

Repository owner · [Roadmap](../ROADMAP.md) · [Modular monolith](0001-modular-monolith.md) · [Foundation](../specs/0001-modular-foundation/spec.md)

## Context and decision

The owner replaced the MySQL 8.4 proposal in the [planning checkpoint](https://github.com/sundarreddyr/kivi/commit/0a7b7723db6d51789c90de67b670b3d2b9c891f7) with hosted Supabase PostgreSQL in Mumbai (`ap-south-1`), targeting Railway Singapore and free allowances. This changes the database engine and deployment provider, not module ownership. Connection latency crosses regions; free services have usage limits and can sleep or pause. The scaffold has no database driver, credentials, migrations or automatic schema generation. Tables remain in the household milestone.

For delivery, the owner chose the existing Railway `production` environment rather than a separate development environment. After an initial local merge onto `main`, the owner selected **`dev` → `main` → CI → Railway** for future changes, replacing the interim main-only working arrangement. Use GitHub Actions for CI and the existing Railway GitHub integration, sourced from `main` with Wait for CI, avoiding a second deployment trigger or a GitHub-held Railway token. The owner opens every GitHub PR from `dev` to `main`.

The owner separately authorized a one-time direct Railway smoke deployment of the current empty scaffold before CI exists. Upload only an isolated allowlisted build snapshot, not the worktree, and identify its exact source independently of the Git commit. This exception does not establish AC-5's CI/CD acceptance, authorize a Git push, waive independent review for the scaffold commit, expose domain behavior or create database tables. Every deployment shares the selected environment's impact.

The configured Supabase PostgreSQL version is unverified; verify it before implementing database wiring or selecting target-engine tests. The earlier local JDBC check is not evidence of application or Railway connectivity. Remote CI and Railway acceptance remain pending; see the [foundation handover](../specs/0001-modular-foundation/spec.md#handover).

## Consequences

This choice retains the [modular ownership](0001-modular-monolith.md) and single deployment while adding cross-region latency and hosted-service availability and allowance limits. Verify configuration before deployment; no cloud changes are authorized by this record.
