# Prompt 01 - Capability audit

Perform a read-only audit using AGENTS.md and .agents/orchestration/capability-detection.md. Do not launch agents, edit files, change configuration or expose secrets.

Return a table of visible sessions, provider, authentication evidence, read/write scope, command access, delegation and context sharing, worktree support and approval limits. Mark unknowns. Distinguish skills visible in this session from files on disk.

Apply docs/PROJECT_CONTEXT.md and .agents/orchestration/role-assignment.md. For the requested task, name the recommended lead, the deciding capabilities and whether an authorized transfer is possible. If no task was supplied, compare a bug fix and a read-only review as examples. Do not transfer control during the audit.

Recommend the smallest viable mode, explain any blocked roles and identify what would require a separate smoke test. Do not run that test.
