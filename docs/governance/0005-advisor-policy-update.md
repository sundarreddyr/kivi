---
created_at: "2026-11-16T18:16:01+05:30"
created_by: "Codex / Advisor-and-Java-style session"
updated_at: "2026-11-16T18:16:20+05:30"
updated_by: "Codex / Advisor-and-Java-style session"
---

# Advisor review and Java style policy update

Owner authorization: continue adding detailed Advisor review criteria, then require Google Java Style for Java changes. Actor: Codex / Advisor-and-Java-style session. Time: 2026-11-16T18:16:01+05:30. Scope: instructions, templates, references and whitespace-only formatting of the existing uncommitted main class; no feature, spec, API, dependency or CI change.

Decisions: adopt Google's engineering review foundation with separately labeled Kivi agent checks; require the official Java guide, keep local reference links rather than a full copied guide, and defer formatter integration to the planned build/CI work. Manual review covers formatting and non-formatting rules; actual mandatory checks remain gates. Strict style does not imply that a formatter enforces every rule.

Review evidence: official Google review criteria, review standard, Java guide and formatter README consulted 2026-11-16. Main-class indentation adjusted to two spaces without behavior change. Formatter execution is not claimed. Existing startup dependency/network blocker remains unresolved; this policy update does not establish compilation or service startup.

Validation: scripts/check.py and git diff --check passed. Limited manual Java formatting checks confirmed spaces, two-space block indentation, line lengths within 100 and explicit imports for KiviApplication.java; this is not a full formatter run. Independent Advisor review pending. No commit/push performed.

## Latest handover
1. Detailed Advisor and Java style instructions added; worktree uncommitted.
2. Entry points, workflow index and PR template link the new rules.
3. References record sources/date and deferred formatter integration.
4. Startup remains blocked as documented under docs/development/; no runtime result claimed.
5. Next: complete documentation checks and independent review; no product spec yet.
