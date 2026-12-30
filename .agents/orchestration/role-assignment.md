# Assign responsibilities

1. Read the user's request and project constraints. Apply provider restrictions, sharing limits, cost limits and required reviewers before ranking candidates. Leave incompatible assignments unfilled.
2. Select one [coordinator](../team/coordinator.md) using the rules below before assigning contributors.
3. Match evidence from the [capability check](capability-detection.md) to the roles below. Prefer an explicit permitted preference, then the current capable session for routine work. Avoid extra sessions without a specific benefit.
4. Choose an [execution mode](execution-modes.md). Before delegating, state the owner, allowed files, acceptance checks and how results will return.

## Select the lead once per task

- Honor a user-selected lead and required project constraints. If they conflict or the requested lead is unavailable, explain the gap and offer a handoff before substituting anyone.
- For a narrow task, keep a capable active session solo. Otherwise list the essential steps and the evidence needed for acceptance. Use only confirmed capabilities of permitted sessions. Never infer skill from a model name or launch agents to compare them.
- A viable lead can inspect the relevant work, evaluate the results and cover every essential step directly or through authorized contributors. Preserve any required independent reviewer. If no lead qualifies, report the gaps and continue only feasible, authorized work.
- Prefer the viable lead that can perform the most essential steps directly. Break ties by project preference, then the active session, then the fewest handoffs. If still tied, use the first eligible session in the capability check. For team work or a proposed switch, name the choice and the deciding evidence.

| Task | Essential capabilities to compare |
| --- | --- |
| Bug fix | Reproduce the failure, edit the affected code and run regression tests |
| Architecture | Inspect affected interfaces, dependencies and project constraints |
| Feature | Trace affected subsystems, integrate changes and run acceptance checks |
| Review only | Inspect the complete diff and baseline read-only, with independence when required |

Transfer control only when authorized and supported by the client. Pass the goal, baseline, permissions, checks and cycle count. The original lead stops coordinating once the new lead confirms ownership. A delegated worker cannot take over. If transfer is unavailable, label the choice a recommendation and keep the active session in charge of permitted work. Offer a manual transfer if needed.

Keep the same lead through retries and reviews. Reconsider only on user request or loss of required access. Follow [fallback](fallback.md) and preserve the [cycle count](../../AGENTS.md#loop-prevention).

## Contributor access

| Role | Minimum access |
| --- | --- |
| [Architect](../team/architect.md) | Relevant source or design context and constraints |
| [Developer](../team/developer.md) | Authorized edits to the assigned files |
| [Tester](../team/tester.md) | Access to the relevant checks and environment for any claimed execution |
| [Reviewer](../team/reviewer.md) | Complete review target and surrounding context, read-only assignment, separate non-author session for independence |

If a role lacks access, follow [fallback](fallback.md). Never present a proposed command as a test result.
