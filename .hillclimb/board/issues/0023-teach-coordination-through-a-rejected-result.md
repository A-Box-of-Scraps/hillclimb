# Teach coordination through a rejected result

- Status: resolved

## Problem

Closing every issue can leave the original problem intact. A happy-path example never asks the reader to decide whether
to say no.

## Goal

Let a reader coordinate offline editing and synchronization across devices, reject an inadequate result and try again.

## Acceptance criteria

- `your-first-batch.md` demonstrates parallel work, individually sound intermediate states, a combined failure,
  additional work and human acceptance.
- `coordinate-a-batch.md` helps a human define the target, adapt the issue list, use the board, inspect evidence and
  conduct a retrospective.
- The exercise works without the distributed tools and leaves responsibility for the outcome with a human.

## Verification

Stop at the first demonstration. Ask the reader to show why the batch stays open, identify the next gap and later
demonstrate the improvement against the original baseline.

## References

- [Batch guidance](../../../hillclimb/templates/batch.yaml)
- Project owner discussion on human documentation, human acceptance.

## Resolution

Replayed [the two-device exercise](../../../docs/tutorials/your-first-batch.md) in both orders. The first combined
proposal kept both edits but revived a discarded copy. Remembering which version was discarded kept the final speech
intact without losing a later edit. [The coordination guide](../../../docs/how-to/coordinate-a-batch.md) covers the
decision and follow-up. This is a tabletop result, not a test of a real sync engine.
