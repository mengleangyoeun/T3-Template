# Choose an execution mode

| Mode | When to use | How to work |
| --- | --- | --- |
| Solo | One usable session, no delegation permission, or a narrow task | Plan, implement, test and self-review in sequence within available permissions. |
| Same-provider | One provider can run separate authorized sessions | Keep one coordinator and give an independent session a bounded assignment. |
| Mixed-provider | Multiple authorized providers can exchange the necessary context through available tools | Route each task to a capable session. Confirm the recipient has the correct baseline. |
| Manual | Native routing is unavailable and the user wants a separate session | Prepare a [handoff](handoff.md) for the user. Record the result as pending until it returns. |

Use the smallest sufficient mode. Access to several models in a selector does not establish separate sessions. Concurrent writers require isolated worktrees and disjoint ownership. Otherwise serialize edits.
