# Setup guide

[Working examples](DEVELOPMENT.md)

## What you need

Open T3 Code with any coding provider that can read your workspace. For guided installation the session also needs permission to edit the target. Choose a [provider entry point](PROVIDERS.md). One session is enough to begin.

You can use a ZIP download without Git. Git is useful for inspecting changes and required for the worktree workflow. The template itself needs no build step. The target application may have its own runtime, dependencies and test tools.

## 1. Identify the two folders

The **source** is this template. The **target** is the project that will receive it. Keep them separate so the setup cannot accidentally modify the master copy.

For example, on Windows you might have the following sibling folders.

```text
C:\Projects\
    T3-Template\       source
    InventoryApp\      target
```

Open the source folder in a terminal and run `Get-Location` in PowerShell or `pwd` on macOS or Linux. Copy the full path. Check that it contains both `AGENTS.md` and the hidden `.agents/` directory. If you extracted an archive, look inside any extra wrapper directory.

## 2. Choose an installation method

### Guided setup

Open the target in T3 Code. Use the [new project prompt](../prompts/00-setup-new-project.md) for an empty folder or the [existing project prompt](../prompts/00-setup-existing-project.md) for an application. Replace the source placeholder in the chat with the path from step 1.

For a new project, try this brief.

> Build an inventory tracker for a small shop. The first milestone lets a clerk add an item and find it by name. The stack is undecided. Set up the team and documentation only.

Select **Include starter app** only when you want the agent to generate application files and install local dependencies. If your framework requires an empty folder, scaffold before merging the team files.

### Manual setup

Inspect existing instructions and local changes first. Merge these paths into the target root, preserving any project-specific rules.

| Source | Target action |
| --- | --- |
| `LICENSE` | Keep the template notice as `.agents/T3-Template-LICENSE`. Leave the application license in place. |
| `AGENTS.md` | Merge relevant guidance with existing instructions. |
| `CLAUDE.md` and `GEMINI.md` | Merge the pointers to the shared rules. Preserve existing client-specific instructions. |
| `.agents/` | Include all roles, workflows and skills. Compare conflicting skill names before replacing anything. |
| `docs/` | Populate the project context. Keep existing application architecture and decisions intact. Put team guidance in separate files if names collide and adjust links. |
| `prompts/` | Copy reusable prompts and preserve custom prompts. |

Keep the project's own README, Git metadata and ignore rules. Omit the template's root README, Git configuration and optional global preferences.

### Optional global preferences

Review the Codex preferences in `global/codex/AGENTS.md` and Antigravity preferences in `global/antigravity/GEMINI.md` in the master template. Merge only rules you want across all projects, after checking your provider's supported instruction location. Project-only setup requires no global changes.

## 3. Verify the target

- [ ] Start a fresh session in the target. Ask it to summarize the applicable instructions and cite the files it read.
- [ ] Check that [project context](PROJECT_CONTEXT.md) identifies the product, constraints and verified commands. Mark unknown commands explicitly.
- [ ] Run the [capability audit](../prompts/01-capability-audit.md). Record what the session can actually access.
- [ ] Before parallel work, run the [read-only smoke test](../prompts/03-delegation-smoke-test.md). Compare file evidence from both sessions. A successful read-only test does not establish isolation for concurrent edits.
- [ ] Review the target diff and untracked files. In a Git project use `git status --short` and `git diff`. Inspect new files separately.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| Source folder cannot be read | Verify the path and workspace permissions. Use the manual method if the session can only access the target. |
| Skills are missing from the session | Check that hidden files were copied. Reopen the project and reference the relevant `.agents/skills/<name>/SKILL.md` directly if needed. |
| No second provider is available | Continue solo or supply a manual review brief to an authorized independent session. Record review as pending until it returns. |
| New project has no tests yet | Verify the documented milestone and workflow. Keep build and test commands unverified until there is runnable code. |
| A template file conflicts with project rules | Keep the project's file, compare the differences and merge only compatible instructions. |

## Migrating from provider-specific roles

Merge the new shared instructions and both provider pointers. Copy the new orchestration and provider folders. Compare your old team files with the five roles in [team architecture](ARCHITECTURE.md). Transfer custom constraints to the matching roles, update local references and check for stale provider preferences in global instructions. Retire superseded files only after confirming nothing still links to them.

## Updating a project

Changes to the master copy do not propagate automatically. Compare the updated template with the target, merge selected changes and rerun the relevant checks. Preserve project context, decisions, ownership rules and local customizations.

## Removing the template

Use the installation diff or your pre-setup backup to identify what was added. Remove only template files you no longer use. For shared files such as `AGENTS.md`, undo just the imported sections. Keep project-specific decisions and later edits. If you opted into global preferences, review those separately. Reopen the target and check which instructions remain active.
