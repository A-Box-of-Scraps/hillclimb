# Show issue and batch status counts on the board

- Status: resolved

## Problem

The board showed empty Available and Assigned sections even with two open issues and thirty resolved ones. A reader
could not see that outstanding work existed without inspecting the records.

## Goal

Let a human see the distribution of issues and batches by status at a glance, without running a command.

## Acceptance criteria

- Show one compact summary per collection above Available and Assigned, for example `**Issues:** 2 open - 0 blocked - 30
  resolved - 0 cancelled`.
- Include zero counts and use status names and order from the project's templates. Count each record once.
- Preserve the active batch listings and ownership information. Do not list individual issues.
- Validation detects stale counts. Regenerating an up-to-date board leaves it unchanged.

## Verification

Generate a board with no active batches and outstanding issues. Change statuses, check that validation fails, then
regenerate and compare both summaries with the records. Check a customized template and an assigned blocked batch.

## References

- [Keep the generated board consistent during landing](0033-keep-the-generated-board-consistent-during-landing.md)

## Resolution

The board now summarizes issues and batches in template order, including statuses with zero records. Existing batch
listings are unchanged. Both full and board-only validation catch stale issue counts.

The repository gate passed 54 tests. In a separate local landing trial, two branches each resolved one of two open
issues. Both summaries showed one open and one resolved. The verified and pushed board showed zero open and two resolved
after regeneration.
