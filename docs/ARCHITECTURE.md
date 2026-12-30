# Agent team architecture

The project owner sets priorities, approves significant scope changes and controls release decisions. The coordinator chooses the smallest team that can complete the work.

| Role | Typical session | Deliverable |
| --- | --- | --- |
| [Team lead](../.agents/team/team-lead-codex.md) | Codex | Scope, assignments, integrated result and verification report |
| [Architect](../.agents/team/architect-antigravity.md) | Antigravity | Read-only analysis of interfaces, alternatives and risks |
| [Implementer](../.agents/team/implementer-codex.md) | Codex | Scoped changes, tests and integration notes |
| [Reviewer](../.agents/team/reviewer-independent.md) | Independent session | Findings tied to the actual diff, with severity and reproduction steps |
| [Tester](../.agents/team/tester-codex.md) | Codex | Commands, observed results, failures and coverage gaps |

## Handoffs

The lead gives each contributor the same baseline, goal, acceptance criteria, allowed files, exclusions and expected checks. Include relevant uncommitted changes when sharing a review target. Never assume sessions share conversation history.

Work sequentially when tasks depend on the same interface. For parallel implementation, agree on contracts first, assign one writer per file and isolate edits in separate worktrees. The lead inspects the integrated diff and repeats affected checks.

## Example review brief

> Review the search change in the supplied diff. Check empty queries, whitespace and clearing the filter. Stay read-only. For each confirmed defect, report the file, line, reproduction steps and impact. List anything you could not verify.

If native delegation is unavailable, pass the same brief and diff to an authorized separate session. Label a self-review accurately.
