# Two projects, two ways to start

These examples show the requests to send and evidence to look for. They work with a single session. Keep the template in a separate source folder and follow the [setup guide](SETUP.md).

## A new inventory app

In an empty folder, paste the [new project prompt](../prompts/00-setup-new-project.md). Set the source path and use this brief.

> Stockroom helps a shop clerk find items by name. Start with team and docs only. The first milestone is a search that ignores capitalization. Clearing the search should restore the original list. Leave the stack undecided. Work solo.

Check the project context for the two observable behaviors. You should see the team files and a project README. There should be no application dependencies or claimed test results.

When you are ready for code, choose a stack and use [Start a feature](../prompts/04-start-feature.md).

> Build a small Python command-line search with a list of items. Searching for “pen” must find “Pen” and “Pencil” in their original order. An empty query must return all items. Add tests and show the command and results.

## An existing order export

Start with the [existing project prompt](../prompts/00-setup-existing-project.md). Record the current Git status first. Verify that application files, existing documentation and in-progress edits survived setup. Resolve any reported instruction conflicts before assigning work.

> Follow the bug-fix workflow. Our CSV export splits a customer called “Lee, Ana” into two columns. Reproduce it using synthetic data. Keep the public API and column order unchanged. Verify the output by reading it back with a CSV parser.

With a separate reviewer, share the authorized diff and ask:

> Review only. Check commas, embedded quotes, line breaks and empty names. Confirm the parsed column count and round-trip values. Cite the file and line for each defect, and identify any checks you could not run.

If the reviewer cannot access the diff, use a [manual handoff](../.agents/orchestration/handoff.md). If you only have one session, record a self-review and flag any outstanding independent review requirement.
