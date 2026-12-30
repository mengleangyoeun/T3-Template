# Repository Agent Instructions

## Core principles
- Understand the existing system before changing it.
- Clarify ambiguous requirements before implementation.
- Prefer small, reviewable, testable changes.
- Preserve existing behavior, routes, data contracts, and assets unless explicitly asked to change them.
- Use evidence for technical claims and verification results.

## Task sizing and routing

The primary agent owns scope, integration, verification and delivery. Read docs/PROJECT_CONTEXT.md when available. Keep secrets and private data out of prompts, logs, source and reports.

Choose a workflow under .agents/workflows/ and load only relevant roles and skills.

| Work | Workflow | Default approach |
| --- | --- | --- |
| Narrow change | small-task.md | One agent implements and checks the diff. |
| Defect | bug-fix.md | One agent reproduces and fixes it. Compare hypotheses when the cause remains unclear. |
| Contained feature | feature-development.md | One implementer plus independent review when risk warrants it. |
| Large feature | feature-development.md | Map interfaces first. Separate architecture, implementation, review and QA where useful. |
| Review only | code-review.md | Inspect the requested diff read-only. |
| Release readiness | release.md | Verify the candidate and report a go/no-go decision. |

## Before editing
1. Read project instructions and relevant documentation.
2. Inspect Git status and the relevant code.
3. Establish current behavior and available tests.
4. Proceed with clear, low-risk work within the request. Ask only about unresolved choices that materially affect the solution.
5. For substantial, high-risk or uncertain changes, present scope, acceptance criteria, risks, affected files and checks. Obtain approval before implementation if that scope has not already been approved. Revisit approval only for material changes.

## Implementation
- Follow established project conventions.
- Avoid unrelated refactors, dependency upgrades, and formatting churn.
- Keep changes within assigned ownership.
- Add or update tests where appropriate.
- Do not overwrite user work.

## Collaboration
- Start discovery in the active session. For each new task, honor an explicit lead or automatically select one using .agents/orchestration/role-assignment.md. Keep narrow work solo when the current session can complete it. Assigned agents never select a lead.
- For a new session or changed availability, inspect visible capabilities without spawning agents. Read .agents/orchestration/capability-detection.md and .agents/orchestration/role-assignment.md before splitting work. Honor project restrictions in docs/PROJECT_CONTEXT.md and explicit user choices.
- Select solo, same-provider, mixed-provider or manual mode using .agents/orchestration/execution-modes.md. Only delegate when authorized. Never infer permissions from a connected provider.
- Use .agents/team/coordinator.md and .agents/orchestration/handoff.md for assignments. If access changes, follow .agents/orchestration/fallback.md. Never silently substitute a requested provider.
- Assign one writer per file/subsystem.
- Agree interfaces before parallel implementation.
- Use isolated worktrees for simultaneous edits or serialize them.
- Keep reviewers read-only. Supply the actual diff and relevant new files. Evaluate findings against evidence and rerun affected checks after fixes.
- If native delegation is unavailable, disclose the limitation and offer explicit handoff prompts.

## Loop prevention
- Only the coordinator may delegate. Assigned agents must return results or blockers directly to the coordinator and stop. Assigned agents may not spawn agents, pass work to peers or start another review.
- Finish when the acceptance criteria and required checks are satisfied. Allow at most two review-and-fix cycles per task, including self-review. The initial review is the baseline. Each round of corrections and verification counts as one cycle. Group related findings into one round.
- Record the cycle count, outstanding findings and latest evidence in each handoff. Switching agents, providers or sessions does not reset the count.
- Stop the affected task early if the same blocker recurs without measurable progress or a disagreement cannot be resolved from evidence. Do not repeat an unchanged assignment.
- If work remains blocked or the two cycles are exhausted with unresolved findings, report the attempts, evidence and open checks. Ask the user for a decision before retrying. Continue unrelated work within scope.

## Verification
- Run the narrowest relevant tests first, then broader checks as practical.
- Report commands actually run and their real outcomes.
- Distinguish confirmed defects, assumptions, and untested areas.

## Approval gates
Plan approval alone does not authorize external actions. Do not commit, tag, push, deploy, run destructive operations, delete user data, rotate credentials, or modify production resources without explicit owner approval.

## Completion report
Report the outcome, files changed, actual contributors and their work, commands and results, untested areas and remaining risks. Name the mode and actual sessions for delegated work. Say when work was solo and label self-review explicitly. Distinguish proposed handoffs from completed reviews. Keep routine reports brief.
