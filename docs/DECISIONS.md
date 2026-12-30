# Architecture Decision Log

Add newest decisions at the top.

## ADR-001 — Codex-led coordination
- Status: Default
- Decision: Codex coordinates decomposition, implementation, integration, and delivery evidence.
- Reason: Keep one accountable integration owner.
- Trade-off: Antigravity findings require explicit handoff.

## ADR-002 — Antigravity as independent architect/reviewer
- Status: Default
- Decision: Antigravity researches architecture and performs read-only review where available.
- Reason: Independent analysis can challenge implementation assumptions.
- Trade-off: Context may need to be transferred manually.

## ADR-003 — Lifecycle workflow
- Status: Default
- Decision: Use discover → specify → architect → build → verify → review → ship.
- Reason: Cover the whole engineering lifecycle without forcing every task into a large team.

## ADR-004 — Evidence and approvals
- Status: Required
- Decision: Report actual test evidence; require owner approval for commit, push, deployment, destructive migrations, and production changes.
- Reason: Reliability and control over irreversible actions.
