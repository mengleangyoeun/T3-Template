# Choosing a provider and team size

Use the session you already have. These files guide the assistant's decisions. Your client controls which tools, accounts and other sessions it can use.

## Start a session

| Current client or model | Instructions to read |
| --- | --- |
| [Codex](../.agents/providers/codex.md) | [AGENTS.md](../AGENTS.md) |
| [Claude](../.agents/providers/claude.md) | [CLAUDE.md](../CLAUDE.md) points to the shared rules |
| [Gemini](../.agents/providers/gemini.md) | [GEMINI.md](../GEMINI.md) points to the shared rules |
| [Another provider](../.agents/providers/generic.md) | Ask it to read [AGENTS.md](../AGENTS.md) directly |

If you are unsure which files the client loads, paste this into the target project.

> Read AGENTS.md and docs/PROJECT_CONTEXT.md. Run prompts/01-capability-audit.md without launching agents. Tell me which tasks you can perform in this session, which require another session and which capabilities are unknown.

## Choose a mode for today's task

**One Gemini session**

> Work solo. Reproduce the search bug, fix it, run focused checks and self-review the diff. Report anything you cannot verify.

**Two sessions with the same provider**

> If authorized and supported, use one additional Claude session to review the current Claude session's changes read-only. Give it the full diff. Leave the independent check pending if you cannot launch it.

**Several providers**

> Use Gemini as lead and Codex for implementation. Claude may review the diff read-only. Share only the approved files. If a requested provider is unavailable, tell me which work can still proceed before changing assignments.

**Separate chats**

> Prepare a [manual handoff](../.agents/orchestration/handoff.md) for a reviewer. Include the baseline, allowed context, acceptance criteria and checks. I will transfer the brief and return the findings.

## Switching providers mid-task

When a quota runs out, keep the current diff and record which checks actually ran. Confirm the old writer has stopped. Give the next authorized session the baseline, changed files and remaining tasks. Ask it to inspect the current state before continuing. See [fallback rules](../.agents/orchestration/fallback.md).

## Set lasting preferences

Use the team section of [project context](PROJECT_CONTEXT.md) for durable restrictions. For example, allow only one session by default, require an independent review for migrations, or restrict customer data to an approved provider. Leave transient availability out of these settings. A preference cannot enable a missing tool or grant permission to share private files.
