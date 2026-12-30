# Prompt 01 — T3 Code Capability Audit

Act as a tooling auditor. Do not modify project files.

I use T3 Code with OpenAI Codex and Google Antigravity. Inspect the capabilities actually available in this installation and report only what you can verify.

Check:
1. Connected providers and authentication status (do not reveal secrets).
2. Whether T3 Code supports native subagents or agent teams.
3. Whether it can run provider sessions in parallel.
4. Whether agents share repository context, conversation context, or files.
5. Whether Git worktrees/branches can be created or selected.
6. Permission and approval controls for file edits, terminal commands, Git, and deployment.
7. Any limitations or unsupported assumptions in this starter kit.

Return a table with Capability / Available? / Evidence or test / Limitation.
Do not claim a capability based only on a product name or documentation snippet. Do not make configuration changes. Check which skills under .agents/skills/ appear in the session. Distinguish files on disk from loaded skills. Mark unavailable evidence as unknown. Do not launch agents. Recommend prompts/03-delegation-smoke-test.md as a separate step.
