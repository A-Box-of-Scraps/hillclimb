# Teach one improvement without installing Hillclimb

- Status: resolved

## Problem

A developer can copy an issue template and still hand an agent a premature specification with no way to tell whether the
result helped.

## Goal

Let a reader practice one complete improvement and transfer what they learned to their own issue.

## Acceptance criteria

- `your-first-improvement.md` starts with a lost draft and ends with a repeatable check for the original pain. An
  inadequate attempt fails along the way.
- `write-an-issue.md` contrasts an implementation prescription with a verifiable gap and shows when an implementation
  constraint is justified.
- No Hillclimb command, fixed agent vendor or prior reading is required.

## Verification

Follow the tutorial from its stated starting point. Use the guide on a different pain point and ask another contributor
to identify success without seeing a proposed solution.

## References

- [Issue guidance](../../../hillclimb/templates/issue.yaml)
- Project owner discussion on human documentation, the first tutorial.

## Resolution

Ran the Python blocks from [the tutorial](../../../docs/tutorials/your-first-improvement.md) in a temporary directory.
The disk check passed on the broken app. The restart check reported an empty string, then passed with a trial fix that
also preserved a different draft and handled an empty directory.
[The issue guide](../../../docs/how-to/write-an-issue.md) applies the same approach to losing a final word when closing
a tab.
