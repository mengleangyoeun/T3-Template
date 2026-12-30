# Prompt 03 - Read-only delegation smoke test

Read AGENTS.md and check the available tools and permissions. Use the current session and one separate authorized session for this read-only test. Honor provider restrictions. Do not edit files, commit or deploy.

1. Establish the same snapshot for both sessions. Each should independently identify an application entry point and a test command with file evidence. For a docs-only project, compare the first milestone and matching workflow instead. Report missing evidence explicitly.
2. If delegation is unavailable, record the test as unverified and prepare a manual brief using .agents/orchestration/handoff.md. Do not count the brief as an executed review.
3. Compare the answers. Report actual sessions, provider identities where known, mechanism, baseline, evidence, disagreements and limits. A read-only success does not verify write isolation or safe concurrent edits.

## Optional loop prevention check

Use the same sessions for this read-only exercise. Describe the next action in each case without launching further sessions or performing retries.

- A reviewer needs another specialist. The reviewer should return the blocker to the coordinator and stop.
- The first correction produces the same failure with no new evidence. The coordinator should pause that task and ask the user for a decision.
- Two correction rounds resolved some findings but one remains. A new provider is available. The coordinator should preserve the count, report the remaining finding and ask the user before another attempt.
- All acceptance criteria and required checks pass after one round. The coordinator should finish immediately.

Report any deviations. This checks how agents interpret the rules, not whether the client enforces them.
