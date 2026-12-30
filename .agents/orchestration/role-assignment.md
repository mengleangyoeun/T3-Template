# Assign responsibilities

1. Read the user's request and project constraints. Apply provider restrictions, sharing limits, cost limits and required reviewers before ranking candidates. Leave incompatible assignments unfilled.
2. Keep the active session as [coordinator](../team/coordinator.md) unless the user specifies another lead. If the requested lead is unavailable, report that and offer a handoff.
3. Match evidence from the [capability check](capability-detection.md) to the roles below. Prefer an explicit permitted preference, then the current capable session for routine work. Avoid extra sessions without a specific benefit.
4. Choose an [execution mode](execution-modes.md). Before delegating, state the owner, allowed files, acceptance checks and how results will return.

| Role | Minimum access |
| --- | --- |
| [Architect](../team/architect.md) | Relevant source or design context and constraints |
| [Developer](../team/developer.md) | Authorized edits to the assigned files |
| [Tester](../team/tester.md) | Access to the relevant checks and environment for any claimed execution |
| [Reviewer](../team/reviewer.md) | Complete review target and surrounding context, read-only assignment, separate non-author session for independence |

If a role lacks access, follow [fallback](fallback.md). Never present a proposed command as a test result.
