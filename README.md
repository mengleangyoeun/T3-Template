# T3 Agent Team Template

**Start with one coding assistant. Add a team when the work calls for it.**

[New project](prompts/00-setup-new-project.md) · [Existing project](prompts/00-setup-existing-project.md) · [Examples](docs/EXAMPLES.md) · [Provider guide](docs/PROVIDERS.md)

T3 Agent Team Template gives Codex, Claude, Gemini and other coding assistants a shared playbook. The lead checks which tools and sessions it can use, picks a workflow and assigns roles within your permissions.

The template is Markdown. It requires no packages, installs no providers and launches no agents on its own. Your client controls access and delegation.

## Quick start

[Download the ZIP](https://github.com/mengleangyoeun/T3-Template/archive/refs/heads/main.zip) and extract it, or clone the repository.

```sh
git clone https://github.com/mengleangyoeun/T3-Template.git
```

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

You can name a lead or let the assistant [choose one for the task](.agents/orchestration/role-assignment.md). For example, if two sessions can edit a bug fix but only one can reproduce the failure and run the tests, that session is the better choice. Small tasks stay with the current session when it can finish them. If your client cannot transfer control, the assistant recommends the switch and explains why.

You decide which providers may receive project data. The coordinator chooses the smallest team that can do the work.

```mermaid
flowchart TD
    Task[Your request] --> Check[Check tools, permissions and project rules]
    Check --> Need{Need a second session?}
    Need -->|No| Solo[Work solo and self-review]
    Need -->|Yes| Route{Authorized delegation available?}
    Route -->|Yes| Team[Assign roles across one or more providers]
    Route -->|No| Manual[Prepare a manual handoff]
    Solo --> Report[Report checks and outstanding work]
    Team --> Verify[Verify returned work]
    Manual -->|Results returned| Verify
    Manual -->|Still waiting| Report
    Verify --> Report
```

A self-review leaves any required independent review pending.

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

## How agents avoid loops

Only the coordinator assigns work. Each agent reports back and stops. The coordinator allows up to two rounds of fixes and verification per task and stops sooner if the same issue returns without progress. For example, if a fix leaves the same test failing for the same reason with no new evidence, the coordinator asks you how to proceed.

These [stopping rules](AGENTS.md#loop-prevention) are instructions for agents. The Markdown template cannot interrupt a running session or enforce a runtime limit.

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

## Credits

Thanks to the authors of three projects for sharing practices reflected in this template.

- **Matt Pocock** — [Skills](https://github.com/mattpocock/skills) shows how to clarify requirements through focused questions and split features into small, end-to-end changes.
- **Lauren Tan** — [pstack](https://github.com/cursor/plugins/tree/main/pstack) uses task-specific playbooks to guide agents through different kinds of work.
- **Addy Osmani** — [Agent Skills](https://github.com/addyosmani/agent-skills) connects planning, implementation, verification, review and release in one workflow.

## Contributing and reuse

See [Contributing](CONTRIBUTING.md) for local validation and pull request guidance. The template is distributed under the [MIT License](LICENSE). Keep the copyright and license notice with copies or substantial portions of the template.
