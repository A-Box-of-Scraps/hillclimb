# Detect a stale coordination board

- Status: resolved

## Problem

After an assignment or status change, a committed board can direct someone
to obsolete work even when every individual document is valid.

## Goal

Detect when the board no longer represents current batches without editing it.

## Acceptance criteria

- Full validation fails if active batches have no board or the existing board
  differs from what the generator would write. Report how to regenerate it.
- A project without active batches need not introduce a board. If one exists,
  it must not retain completed work.
- Checking a single issue does not require coordinating unrelated batches.
- Validation never regenerates the board or changes its source documents.

## Verification

Assign a batch, check that validation fails and compare the board before and
after the check. Regenerate and verify success. Repeat after cancellation,
then check a project with no board and only standalone issues.

## Dependencies

- [Generate the coordination board](0006-generate-the-coordination-board.md)

## References

- [Batch template](../../../hillclimb/templates/batch.yaml)
- Project owner discussion on committed generated views and read-only validation.

## Resolution

[validate.py](../../../hillclimb/scripts/validate.py) compares the board with
the generator's output without rewriting it. Tests reproduced missing, stale
and manually edited boards. Each failed with a regeneration command and
passed after regeneration. Targeted issue checks remained independent.
