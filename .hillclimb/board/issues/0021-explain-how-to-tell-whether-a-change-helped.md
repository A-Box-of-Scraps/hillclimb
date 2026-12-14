# Explain how to tell whether a change helped

- Status: resolved

## Problem

A passing check can protect the wrong property. Readers need to know how to recognize that failure and improve the check
without making iteration prohibitively slow.

## Goal

Explain verification, improving the loop and failure modes using examples a developer can challenge.

## Acceptance criteria

- A reader can distinguish a repeatable, on-demand gate from a demonstration that needs a person or an uncontrolled
  real-world event.
- Cover deterministic checks, simulations and model evaluation, including the cost and limits of each. Show how a metric
  can improve while the experience gets worse.
- Show a retrospective turning a missed failure into better verification, and when the cost of a practice outweighs its
  benefit.

## Verification

Offer a passing storage test and a missing note. Ask which property was actually measured, what would catch the failure
next time, and what still calls for human judgment.

## References

- [Retrospective from the V1 trial](../batches/0005-validate-hillclimb-v1.md)
- Project owner discussion on human documentation, verification and trust.

## Resolution

The [verification example](../../../docs/explanation/verification.md) uses the consumer test in which valid paperwork
hides a missing prime. [Improving the loop](../../../docs/explanation/improving-the-loop.md) traces a missed
installation failure to a better trial. [Failure modes](../../../docs/explanation/failure-modes.md) examines misleading
measures and checks people stop running.
