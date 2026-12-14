# Coordinate active batches

- Status: open
- Responsible: Titouan Réthoré

## Context

People coordinate batches, not individual agent assignments. A contributor
should be able to pick up available work or tell who is already handling it.

## Baseline

At `63df08b` the installed validator checks the project documents, but there
is no board generator and no check for an out-of-date view.

## Target

A human can find available and assigned work in one file and trust that
a successful full validation means the view matches the batch documents.

## Acceptance criteria

- A batch moves from Available to the responsible person's group when assigned.
  Blocking remains visible, and accepting or cancelling removes it from the view.
- Editing the assignment alone is enough to make an old board fail validation.
  Regeneration restores agreement without editing the batch or issues.
- Repeating generation produces no diff. A standalone issue never appears.

## Verification

In a disposable copy, replace the installed scripts with the candidate.
Generate and validate the board. Remove the assignment on this batch,
validate before and after generation, then reassign and block it. Check the
links and blocked marker. Close the batch, regenerate and confirm no completed
work remains. Repeat generation and compare the files byte for byte.

## Issues

- [Generate the coordination board](../issues/0006-generate-the-coordination-board.md)
- [Detect a stale coordination board](../issues/0007-detect-a-stale-coordination-board.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Batch template](../../../hillclimb/templates/batch.yaml)
- Project owner discussion on coordinating multiple active batches.

## Log

### 2026-12-14

Used the installed tools to create the issues and this batch. The initial
freshness test passed validation with an active batch but no board, confirming
the gap.

Ran the candidate tools in a disposable copy. Moving this batch to Available,
blocking it under its owner and cancelling it each made the previous board
fail validation. Regenerating restored agreement each time. Restoring the
original assignment reproduced the board byte for byte.

The installed scripts remain at the last accepted revision pending review.
