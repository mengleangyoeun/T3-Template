# Prompt 03 — Delegation Smoke Test

Use the smallest safe task to test whether real delegation works in this T3 Code setup.

Task: inspect the repository and independently identify its main application entry point, test command, and one low-risk improvement opportunity. Do not edit any files.

Use only authorized, available sessions. Give each the same repository revision and request file evidence without secret values. Both should identify the test command independently. If no command exists, report that limitation.

If native delegation is available and authorized:
- Ask one agent/session to inspect the repository structure.
- Ask a second independent agent/session to identify test commands and project conventions.
- Have the coordinator compare results and note disagreements.

If delegation is unavailable or restricted:
- Say so clearly.
- Provide separate prompts that can be run manually in Codex and Antigravity.

Return:
1. Delegation mechanism actually used.
2. Agents/sessions actually launched.
3. Findings with file-path evidence.
4. Differences between findings.
5. Whether read-only delegation worked. This test does not establish write permissions, worktree isolation or safe integration.

Do not modify files, commit, or deploy.
