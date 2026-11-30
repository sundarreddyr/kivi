---
created_at: "2026-11-16T18:58:09+05:30"
created_by: "Codex / dedicated-project-directory session"
updated_at: "2026-11-16T18:58:09+05:30"
updated_by: "Codex / dedicated-project-directory session"
---

# Project directories and migration

Owner preference: coding projects live in dedicated folders under the user's home directory, not default ChatGPT/Codex storage paths. Backend projects use ~/BackEndProjects/<project-name>; frontend projects use ~/FrontEndProjects/<project-name>. The exact parent names BackEndProjects and FrontEndProjects are owner-specified exceptions to the naming convention below. Home-folder placement was explicitly confirmed on 2026-11-16.

New programming/project directories use lowercase kebab-case, such as side-projects or voice-capture, without spaces. Preserve language/framework-required names and external conventions (for example Java package segments); do not rename existing imports/packages or unrelated directories incidentally. Keep all Kivi docs under docs/ except its four agreed root entry files. For future projects, carry these placement/naming instructions into their own AGENTS.md. This repository policy does not claim to change account-wide app settings.

## Kivi migration status
Intended canonical destination: ~/BackEndProjects/kivi. Migration has NOT occurred. The source is still the existing Side projects/kivi checkout. Destination parents do not yet exist. Current session write roots do not include ~/BackEndProjects or ~/FrontEndProjects. The project-management connector failed and computer use rejected access to the desktop app; no app registration is claimed.

Before moving, obtain destination access through the desktop project's folder selection. Preserve the entire checkout including .git, uncommitted/untracked changes, ignored local docs/security, configuration and any artifacts. Do not clone from GitHub for this migration: the remote is not a verified complete copy. Do not publish private files during migration. Do not replace an existing destination or create a second competing working copy.

Once destination access exists: verify destination absence, baseline branch/HEAD/status; move the whole directory; verify branch/HEAD/status, remote, ignored security state and local links at destination. Add the destination repository itself as a local project folder and make it primary before removing the old folder attachment. Reopen the IDE from the new path. Do not retain the old storage location as the working source or introduce a symlink back to it as a workaround.

## Open the same files in the desktop app
Official reference: [Projects and chats](https://learn.chatgpt.com/docs/projects?surface=app), reviewed 2026-11-16. Select Codex in the desktop app. Use the project's menu, Edit project, Add folder, and choose ~/BackEndProjects/kivi after migration. Make the repository folder primary so Git operations and root AGENTS.md discovery use it. A ChatGPT project alone does not automatically grant local-folder access; Work and Codex histories are separate even when they operate on the same files.

To authorize migration before the destination exists, create ~/BackEndProjects and attach that parent as an additional approved folder while retaining the current source attachment. Then the agent can perform and verify the move. Afterward select the kivi repository as primary; narrow/remove the parent attachment if desired. Never edit app databases to manufacture project registration.

## Latest handover
1. Canonical target agreed: ~/BackEndProjects/kivi; source has not moved.
2. New naming default: lowercase kebab-case, with exact owner-specified parent exceptions.
3. Blocker: destination folder is outside current write roots and not yet attached.
4. Owner adds destination parent through Edit project / Add folder; retain source access until verified migration.
5. Agent then moves complete checkout and verifies Git/local state; app UI registration must be confirmed honestly.
