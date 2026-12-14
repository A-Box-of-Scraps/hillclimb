# Coordinate active batches

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

## Context

People coordinate batches, not individual agent assignments. A contributor should be able to pick up available work or
tell who is already handling it.

## Baseline

At `63df08b` the installed validator checks the project documents, but there is no board generator and no check for an
out-of-date view.

## Target

A human can find available and assigned work in one file and trust that a successful full validation means the view
matches the batch documents.

## Acceptance criteria

- A batch moves from Available to the responsible person's group when assigned. Blocking remains visible, and accepting
  or cancelling removes it from the view.
- Editing the assignment alone is enough to make an old board fail validation. Regeneration restores agreement without
  editing the batch or issues.
- Repeating generation produces no diff. A standalone issue never appears.

## Verification

In a disposable copy, replace the installed scripts with the candidate. Generate and validate the board. Remove the
assignment on this batch, validate before and after generation, then reassign and block it. Check the links and blocked
marker. Close the batch, regenerate and confirm no completed work remains. Repeat generation and compare the files byte
for byte.

## Issues

- [Generate the coordination board](../issues/0006-generate-the-coordination-board.md)
- [Detect a stale coordination board](../issues/0007-detect-a-stale-coordination-board.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Batch template](../../../hillclimb/templates/batch.yaml)
- Project owner discussion on coordinating multiple active batches.

## Resolution

The board now shows only active batches, grouped by the responsible human or listed as available. Blocked work stays
visible. Full validation reports a stale board without rewriting it.

The assignment, blocking and closure trial reproduced the expected board at each step. All 15 tests passed on the
reviewed implementation, `2206664`.

## Retrospective

The installed validator still passed when the first active batch had no board. It was checking the previous release's
rules. Running the candidate against a disposable copy of our own documents exposed that difference without disturbing
the working installation.

For future upgrades, repeat the same scenario with the candidate before replacing the installed tools. After
installation, check that the new rule catches the original failure before correcting it.

## Log

### 2026-12-14

Used the installed tools to create the issues and this batch. The initial freshness test passed validation with an
active batch but no board, confirming the gap.

Ran the candidate tools in a disposable copy. Moving this batch to Available, blocking it under its owner and cancelling
it each made the previous board fail validation. Regenerating restored agreement each time. Restoring the original
assignment reproduced the board byte for byte.

The installed scripts remain at the last accepted revision pending review.

Titouan Réthoré accepted the batch. After installing `2206664`, validation flagged this batch's stale assignment without
changing the board. Regeneration removed it, a second run produced identical bytes, and all ten documents passed.
