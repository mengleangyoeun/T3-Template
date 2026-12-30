# Prompt 00 — Set up a new project

Create an empty folder for your project and open it in T3 Code. Copy the block below into a new chat with your chosen provider. Fill in the project brief and fill in the template source path. For a project that already has application files, use the [existing-project prompt](00-setup-existing-project.md).

```text
Set up a new project in the current folder using the T3 Agent Team Template.

Project brief
- Name and purpose — [project name and what it does]
- Users and first milestone — [who will use it and what they should be able to do]
- Preferred stack and constraints — [optional, leave blank if undecided]
- Setup mode — Team and docs only (change to "Include starter app" to scaffold code)

Team preferences (optional)
- Allowed providers, preferred lead and delegation limits [default to this session]
- Delegation smoke test [off unless explicitly requested]

Template source
[Replace with the absolute path to the template folder containing AGENTS.md and .agents/]

1. Verify the source and target paths, including hidden files and Git status.
   Keep the template read-only. Use the open folder as the project root.
   If the source is missing, the roots overlap, or the target is unclear,
   ask for the correct path before editing. Preserve any initial Git metadata,
   instructions, license, README and ignore rules. If an application already
   exists, stop and point me to prompts/00-setup-existing-project.md.

2. Treat unfilled placeholders as unknown. Ask only for missing details that
   affect setup. Summarize the first milestone and observable acceptance
   criteria. Keep undecided stack choices open in team-and-docs mode.

3. Only if I selected "Include starter app", use the requested stack or
   propose one and confirm it if undecided. Before adding template files,
   scaffold the smallest runnable example in the project root. Install only
   the local dependencies needed for it. Never force an overwrite. Run
   relevant startup, test or build checks. Leave feature work for later.
   In the default mode, skip application code and package installation.

4. Merge AGENTS.md, CLAUDE.md, GEMINI.md, .agents/, docs/ and prompts/ from the template.
   Preserve the template MIT notice by copying its LICENSE to .agents/T3-Template-LICENSE
   without overwriting any existing license.
   Merge project instruction pointers without replacing provider-specific rules.
   Record durable team preferences in docs/PROJECT_CONTEXT.md.
   Preserve existing content, skip duplicates and report conflicts.
   Create a project README if missing. Fill docs/PROJECT_CONTEXT.md with
   the brief, first milestone, constraints and verified commands. Adapt
   the architecture, decisions and development notes, distinguishing
   proposals from implemented behavior. Keep the team guidance intact.

5. Validate all four skills and follow prompts/01-capability-audit.md.
   Distinguish files on disk from skills available in this session.
   Only if requested, authorized and available, run prompts/03-delegation-smoke-test.md
   read-only. For a docs-only project, have both sessions independently
   identify the first milestone and matching workflow instead of looking
   for application entry points. Report any unavailable checks.

6. Review the resulting files and report what changed, checks and results,
   open decisions, and one suggested next prompt for the first milestone.

Skip global configuration. Do not expose secrets, create remote resources,
commit, push or deploy.
```
