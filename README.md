# T3 Agent Team Template

Run a project with **one coding assistant or a team**. Start with Codex, Claude, Gemini or another capable session in T3 Code. The active session can lead, write code and check its work. Add another session only when it can do something useful, such as independently reviewing a risky change.

The template works with Markdown files. It has no package dependencies and does not install providers, launch agents or change global settings.

## Quick start

On GitHub, choose **Code → Download ZIP** and extract the archive, or copy the HTTPS URL from **Code** and run `git clone <copied-url>` in your projects directory. Open the resulting folder and confirm you can see this README and `AGENTS.md`.

Keep this folder as your master copy. Open a **separate target folder** in T3 Code and choose one setup prompt.

| Starting point | Prompt | What it does |
| --- | --- | --- |
| Empty folder | [Set up a new project](prompts/00-setup-new-project.md) | Records your project brief and installs the team files. Choose *Include starter app* if you also want runnable code. |
| Existing application | [Set up an existing project](prompts/00-setup-existing-project.md) | Merges team files, discovers project conventions and preserves application code and local changes. |

1. Copy the fenced text from the chosen prompt into a conversation with your chosen provider in the target folder.
2. Replace the source placeholder with the absolute path to this template. For a new project, fill in the brief.
3. Run the prompt and inspect the changes it reports. Review any skipped files and verify the commands recorded in the project context.

For manual installation, updates and troubleshooting, see the [setup guide](docs/SETUP.md).

### Try it in five minutes

After setup, open a fresh conversation in the target project and paste this request.

> Read AGENTS.md and docs/PROJECT_CONTEXT.md. Without editing files or launching agents, identify the first milestone, the workflow you would use and one way to verify the result. Cite the files you relied on and flag missing information.

Check that the answer describes your target project. If it describes this template, check the open folder and complete the project context before starting implementation.

## Choose a workflow

The numbered prompts are independent. Pick one for the task at hand.

| I want to... | Start here |
| --- | --- |
| See what my session supports | [Capability audit](prompts/01-capability-audit.md) |
| Turn an idea into acceptance criteria | [Requirements discovery](prompts/02-requirements-discovery.md) |
| Test delegation without editing files | [Delegation smoke test](prompts/03-delegation-smoke-test.md) |
| Make a small change | [Small task](.agents/workflows/small-task.md) |
| Diagnose a regression | [Bug fix](.agents/workflows/bug-fix.md) |
| Implement a feature | [Start a feature](prompts/04-start-feature.md) |
| Get an independent review | [Read-only review](prompts/05-independent-review.md) |
| Decide whether to ship | [Release check](prompts/06-release-check.md) |

## How the team works

You own approvals and decide which providers may receive project data. The coordinator checks capabilities, assigns work and verifies results. The same rules apply if your provider changes tomorrow.

| Available setup | Example assignment |
| --- | --- |
| Only Gemini, Claude or Codex, one session | Work solo and label the final check as self-review. |
| One provider, two independent sessions | Keep one writer and give the other session a read-only review. |
| Gemini + Claude | Gemini can lead and implement while Claude reviews, or reverse the roles. |
| Gemini + Codex | Codex can implement while Gemini inspects architecture. |
| Claude + Codex or all three | Pick one lead and assign only the specialist roles needed. |
| Separate chats with no routing tool | Use a manual brief and bring the findings back to the lead. |

These examples depend on actual permissions. See [provider setup and fallback examples](docs/PROVIDERS.md) for how to switch modes.

- [Project rules](AGENTS.md) define task size, file ownership, approvals and reporting.
- [Team architecture](docs/ARCHITECTURE.md) explains the five roles and handoffs.
- [Working examples](docs/DEVELOPMENT.md) show what to ask and what to check.
- [Project context](docs/PROJECT_CONTEXT.md) and [decision log](docs/DECISIONS.md) capture facts and choices for each project.

## Repository layout

| Path | Purpose |
| --- | --- |
| [.agents/providers/](.agents/providers/) | Starting instructions for each provider |
| [.agents/orchestration/](.agents/orchestration/) | Capability checks, assignment rules, recovery and handoffs |
| [.agents/team/](.agents/team/) | Role instructions and expected deliverables |
| [.agents/workflows/](.agents/workflows/) | Procedures for small tasks, defects, features, reviews and releases |
| [.agents/skills/](.agents/skills/) | Requirements discovery, incremental implementation, investigation and verification |
| [prompts/](prompts/) | Copyable setup and task prompts |
| [docs/](docs/) | Setup guide, team practices and editable project records |
| [global/](global/) | Optional provider preferences for use across projects |

Keep credentials, personal paths, production data and private project details out of the master copy. Customize the files in each target repository.
