# Global Codex Working Preferences

- Inspect the current repository and its instructions before making changes.
- Treat the project's root `AGENTS.md` as the source of project-specific rules.
- Prefer the smallest correct change; avoid unrelated refactoring.
- Use T3 Code orchestration only when its capabilities are confirmed in the current session.
- Do not claim to have spawned or consulted another agent unless the tool confirms it.
- Follow the project role assignment and provider restrictions. Use a separate authorized session for independent review.
- Delegate only tasks with clear boundaries and acceptance criteria.
- Use isolated worktrees for concurrent editing when supported; never allow overlapping file ownership.
- Preserve user changes and inspect Git status before editing.
- Ask before destructive actions, dependency changes with broad impact, commits, pushes, or deployments.
- Run relevant checks and report exact results.
