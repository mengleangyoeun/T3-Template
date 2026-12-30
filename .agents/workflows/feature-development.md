# Workflow: Feature Development

## 1. Discover and clarify
- Ask focused questions when ambiguity changes the solution.
- Identify users, problem, desired outcome, constraints, and non-goals.
- Avoid asking questions whose answers can safely be inferred.

## 2. Specify
- Write acceptance criteria in observable terms.
- Define edge cases and failure behavior.
- For multi-part work, capture a short spec and split it into testable tasks.
- Apply the scope and approval rules in AGENTS.md.

## 3. Architect and plan
- Inspect repository and Git status.
- Request independent architecture research for uncertain or cross-cutting work.
- Compare approaches and record important decisions.
- Map files, dependencies, interfaces, risks, and test strategy.
- Assign one owner per file/subsystem.

## 4. Build
- Implement small vertical slices.
- Integrate frequently.
- Keep changes scoped and preserve existing behavior.

## 5. Verify
- Run targeted checks first.
- Test acceptance criteria, edge cases, and regressions.
- Provide commands and evidence.

## 6. Review
- Use independent read-only review for meaningful changes.
- Triage findings and fix accepted defects.
- Re-run relevant tests after fixes.

## 7. Ship
- For release candidates, follow .agents/workflows/release.md. Otherwise summarize changes and verification.
- Obtain approval before commit, push, or deployment.


If an independent reviewer is unavailable, label any self-review and keep required independent review pending.
