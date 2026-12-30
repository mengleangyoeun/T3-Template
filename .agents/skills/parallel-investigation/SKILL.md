---
name: parallel-investigation
description: Compare independent hypotheses for difficult bugs, performance issues, or uncertain architecture when multiple approaches are plausible.
---

# Skill: Parallel Investigation and Experiments

## When to use
Use for difficult bugs, uncertain architecture, performance investigations, or multiple plausible technical approaches.

## Method
1. Define the question and success criteria.
2. When authorized and available, assign distinct hypotheses to independent agents. Otherwise test them sequentially and label the results as solo work.
3. Keep experiments isolated and time-boxed.
4. Require each agent to provide evidence, assumptions, and trade-offs.
5. Compare results against the same criteria.
6. Select one approach and document why.
7. Avoid merging competing implementations blindly.

## Guardrails
- Do not parallelize tightly coupled edits.
- Assign clear file ownership.
- Prefer separate worktrees for concurrent code changes.
- If T3 Code cannot launch agents, offer manual prompts if independent review is needed.
