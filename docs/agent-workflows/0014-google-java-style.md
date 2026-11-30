---
created_at: "2026-11-16T18:16:01+05:30"
created_by: "Codex / Advisor-and-Java-style session"
updated_at: "2026-11-16T18:16:01+05:30"
updated_by: "Codex / Advisor-and-Java-style session"
---

# Mandatory Google Java Style

Owner: Senior Engineer implements; Advisor verifies; QA follows the same rules in Java tests. Scope: all new/modified maintained Java code, including test/support code. Google Java Style is the required Java convention, not an optional preference. Preserve behavior; avoid unrelated repository-wide formatting inside functional work. Explicit owner direction takes priority and exceptions must identify scope, reason and approving owner.

Canonical source: [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html). Reviewed 2026-11-16. [Local reference](../references/0001-google-engineering-guides.md) records provenance and tooling. This summary is a navigation aid; the official guide settles detailed questions. Do not silently change project policy when upstream documentation changes: record review date/affected rule and intentionally update guidance. If unavailable, record the uncertainty and resolve it before claiming full compliance.

## Common rules to apply
- UTF-8 source, spaces rather than tabs, two-space block indentation, and the guide's 100-column limit with its documented exceptions.
- Explicit imports, no wildcard imports; group/order imports as specified.
- Braces, wrapping, declaration layout and whitespace follow the guide; do not use AOSP's four-space variant.
- Follow naming rules for packages, types, methods, constants and variables.
- Keep one top-level type per normal class source file and the required source sections; package-info/module-info files follow their special rules.
- Follow programming conventions and required Javadoc, including the guide's actual exceptions. Do not invent a comment requirement for every trivial member.

## Verification and enforcement
Agents must read relevant sections, manually check changed Java now, and have the Advisor report compliance/limitations. Actual violations of mandatory rules require correction; discretionary examples/preferences are not invented blockers.

For repeatable formatting, use [google-java-format](https://github.com/google/google-java-format) in Google mode when available. Formatting alone does not validate naming, intent, documentation completeness or behavior. Record formatter version, command and result; don't claim a formatter ran when it did not. Do not install/change IDE settings or add dependencies as an incidental policy update.

Mechanical integration is deferred with CI/build checks. Before adopting it, pin a Java-compatible formatter/plugin version, add separate format/check commands and a failing check in CI, and review any baseline cleanup as a separate bounded unit. No Maven/CI formatter is configured by this change.

- [ ] Relevant guide sections checked for modified Java files.
- [ ] Formatting check run when available; otherwise manual scope/limitations recorded.
- [ ] Naming, Javadoc and other non-formatting requirements reviewed.
- [ ] No unrelated formatting churn; source metadata updated.
