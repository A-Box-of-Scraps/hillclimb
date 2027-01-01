# Generate the coordination board

- Status: resolved

## Problem

A contributor has to open each batch to tell whether it needs a human, is already assigned or has been completed.

## Goal

Generate a single navigable view of current batches from their documents.

## Acceptance criteria

- `uv run .hillclimb/scripts/board.py` writes only `board/BOARD.md` under the installation. It works independently of
  the current working directory.
- List active batches without a responsible human under Available. Group assigned batches by human under Assigned. Mark
  blocked work in either group.
- Use the batch ID, title and a relative link. Exclude accepted and cancelled batches and all standalone issues.
- Sort people by name and batches by ID. Identical inputs produce identical bytes. A malformed batch must not replace
  the previous board.

## Verification

Create open, blocked, accepted and cancelled batches in a temporary project. Generate the board twice and compare it
with the expected Markdown. Follow the links. Break a batch's status and confirm the last good board survives.

## References

- [Batch template](../../../hillclimb/templates/batch.yaml)
- Project owner discussion on a human coordination board without a Done column.

## Resolution

[board.py](https://github.com/A-Box-of-Scraps/hillclimb/blob/2206664845994d5309a052f2e3c683e13cae443f/hillclimb/scripts/board.py)
generates the two sections from batch documents. The CLI tests verified grouping, numeric order across the 9999
boundary, blocked markers, relative links and exclusion of completed work. Invalid status metadata left the last good
board intact.
