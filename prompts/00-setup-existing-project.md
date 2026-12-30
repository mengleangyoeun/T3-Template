# Prompt 00 — Set up an existing project

Open the project you want to configure in T3 Code. Paste the block below into a new chat with your chosen provider. Replace the source path with the full path to its extracted folder.

```text
Install and configure the T3 Agent Team Template in the current project.

Team preferences (optional)
- Allowed providers, preferred lead and delegation limits [default to this session]
- Delegation smoke test [off unless explicitly requested]

Template source
[Replace with the absolute path to the template folder containing AGENTS.md and .agents/]

Treat the source as read-only. Verify the source and target roots before editing.
If the source is missing, the target is unclear, or the roots overlap, stop
and ask for the correct path.

1. Inspect the target's Git status, existing instructions, documentation,
   project structure and available scripts.
2. Merge only AGENTS.md, CLAUDE.md, GEMINI.md, .agents/, docs/ and prompts/ into the target root.
   Preserve the template MIT notice by copying its LICENSE to .agents/T3-Template-LICENSE
   without overwriting any existing license.
   Merge project instruction pointers without replacing provider-specific rules.
   Record durable team preferences in docs/PROJECT_CONTEXT.md. Keep live
   availability out of the project defaults.
   Preserve existing rules, documentation, README and uncommitted work.
   Skip identical content and avoid duplicate sections on repeat runs.
   Leave unresolved conflicts untouched and report them.
3. Populate docs/PROJECT_CONTEXT.md with verified project facts. Adapt the
   architecture and development notes to the application. Distinguish
   documented decisions from assumptions and untested commands.
4. Validate the four template skills, including their names and descriptions.
   Follow the source's prompts/01-capability-audit.md. Report which skills
   are visible in this session separately from files found on disk.
5. Only if requested, available and authorized, run the source's
   prompts/03-delegation-smoke-test.md against the target in read-only mode.
   If unavailable, report the limitation and provide manual handoff prompts.
6. Inspect the final changes. Report files added, merged or skipped, checks
   actually run, results, conflicts and any remaining setup steps.

Skip global configuration. Do not change application code, dependencies,
environment variables or global settings. Do not install packages, expose
secrets, commit, push or deploy.
```
