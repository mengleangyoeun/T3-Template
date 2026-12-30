# Working with the team

Use these examples in the target project after [setup](SETUP.md). Replace the example behavior with your own requirements.

## Small change

> Follow the small-task workflow. Rename the search button to "Find items". Preserve keyboard behavior and check the accessible name.

One session can implement the change, inspect the diff and report the focused check.

## Bug investigation

> Follow the bug-fix workflow. Clearing the search field leaves an empty list. Reproduce the failure, identify the cause and verify that clearing restores all items.

Expect a reproduction, a focused fix and regression evidence. If several causes remain plausible, use [parallel investigation](../.agents/skills/parallel-investigation/SKILL.md) to compare hypotheses against the same failing case.

## Feature development

> Add a low-stock filter. A quantity equal to the threshold counts as low. Clearing the filter restores the full list. Preserve the current sort order.

1. Resolve choices that affect behavior with [requirements discovery](../.agents/skills/requirements-discovery/SKILL.md).
2. Follow the [feature workflow](../.agents/workflows/feature-development.md). Use a [vertical slice](../.agents/skills/vertical-slice-implementation/SKILL.md) to verify one working path before expanding scope.
3. Test below, equal to and above the threshold. Check filter reset and sort order.
4. Request an [independent review](../prompts/05-independent-review.md) when warranted. Recheck accepted fixes using [evidence-driven verification](../.agents/skills/evidence-driven-verification/SKILL.md).

## Delivery and release

Ask for the files changed, actual contributors, commands and outcomes, skipped checks and remaining risks. A passing test suite only establishes the behavior it covers.

Use the [release check](../prompts/06-release-check.md) to assess readiness. Keep commit, push and deployment decisions separate from the readiness review.
