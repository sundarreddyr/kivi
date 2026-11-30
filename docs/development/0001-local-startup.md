---
created_at: "2026-11-16T18:05:45+05:30"
created_by: "Codex / minimal-Quarkus-startup session"
updated_at: "2026-11-30T08:08:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# Modular Quarkus startup

Owner: Senior Engineer. Scope: the owner explicitly authorized three independently bootable Quarkus modules: Common, Kitchen and Wardrobe. No product feature/spec or HTTP API is introduced.

`common/` owns `ai.kivi.common.KiviApplication` plus the existing Hibernate mappings; `kitchen/` and `wardrobe/` are separately bootable Quarkus applications. Each module has its own `src/main/resources/application.yml`; `quarkus-config-yaml` enables the requested YAML configuration. Persistence remains intentionally inactive pending the approved schema milestone.

## Build the reactor once

```sh
mvn install -DskipTests
```

This installs the shared snapshot that Kitchen and Wardrobe consume. Run it again after a Common dependency change. The compiler release remains Java 21; no Java-version decision is implied here.

## Start one module

```sh
cd common && mvn quarkus:dev
cd kitchen && mvn quarkus:dev
cd wardrobe && mvn quarkus:dev
```

Run one dev-mode process at a time unless you select distinct debug settings; Quarkus dev mode uses the default debug port. Stop with Ctrl+C. The current Arc-only scaffold exposes no HTTP endpoint or listener; an HTTP API requires an explicitly authorized extension/change and synchronized contracts.

## Verification

- `mvn -q test` and `mvn -q install -DskipTests` completed at the restructuring candidate.
- `mvn quarkus:dev` started and shut down cleanly from each of `common/`, `kitchen/`, and `wardrobe/` on 2026-11-30 IST.
- No API-affecting change occurred: OpenAPI/Postman updates are not applicable. No commit/push or independent QA/Advisor review is claimed.

## Recovery
Move the three source modules back only through a reviewed source-layout change; do not attempt to recover by deleting a database. No database migration, external write or application state is involved. Read docs/security only for local restricted findings, never for publication.

## Handover
1. Common, Kitchen and Wardrobe are flat peer Maven modules with `ai.kivi` coordinates.
2. Existing persistence now lives in `ai.kivi.common.persistence`; no schema/migration behavior was enabled.
3. YAML replaces application-properties files, enabled by `quarkus-config-yaml`.
4. Root test/install and all three direct dev-mode smoke checks completed; no APIs or endpoints exist.
5. CRUD/migration decisions and independent QA/Advisor review remain pending.
