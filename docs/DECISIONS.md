# Architecture Decision Log

Add newest decisions at the top.

## ADR-001 - Capability-based coordination

The active session starts discovery. Unless the user names a lead, apply the [task-based selection rules](../.agents/orchestration/role-assignment.md) once per task. Choose roles by verified access, project policy and task requirements. Keep provider preferences in project context and reassess availability each session.

## ADR-002 - Independent review

A different session that did not author the change can review it even when both sessions use the same provider. Record self-review separately. Required independent review remains pending until evidence returns.

## ADR-003 — Lifecycle workflow
- Status: Default
- Decision: Use discover → specify → architect → build → verify → review → ship.
- Reason: Cover the whole engineering lifecycle without forcing every task into a large team.

## ADR-004 — Evidence and approvals
- Status: Required
- Decision: Report actual test evidence; require owner approval for commit, push, deployment, destructive migrations, and production changes.
- Reason: Reliability and control over irreversible actions.
