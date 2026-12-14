# Verify a fresh consumer workflow

- Status: resolved

## Problem

Our checks exercise individual commands and our own installation. They do
not demonstrate that the distributed files alone support the entire workflow
in another project.

## Goal

Take a new consumer from a title to a verified remote improvement using the
five public commands, without borrowing Hillclimb's development environment.

## Acceptance criteria

- Use only the distributable scripts and templates in a disposable Git
  repository with no Python project, development tasks or user Git settings.
- Author a project, issue and batch, then generate and validate the board.
- A consumer-specific check rejects a plausible but incorrect result without
  advancing the target. A corrected candidate lands at the exact gated SHA.
- Closing the batch clears it from the board. The checkout stays clean.
  Keep a repeatable check for the scenario.

## Verification

Use a local bare remote with a non-main default branch. Run the scripts
through `uv run`. Compare the target before and after each landing attempt,
inspect the delivered files and confirm the consumer can revalidate them.

## References

- [Previous batch retrospective](../batches/0004-land-verified-candidates.md)
- [Distributable files](../../../hillclimb/)

## Resolution

The [consumer regression test](../../../tests/test_consumer.py) creates a
prime table in a disposable repository. A table missing 19 passed document
validation but failed the project's gate. The batch target stayed put.
The corrected issue landed on the batch branch while `trunk` stayed unchanged.

After simulated acceptance, a fresh clone contained all eight primes below
20, the exact commit the gate reported and no active batch. Both checkouts
were clean. A separate offline run used only Git, uv and Python on PATH,
with cached dependencies and no project virtual environment.
