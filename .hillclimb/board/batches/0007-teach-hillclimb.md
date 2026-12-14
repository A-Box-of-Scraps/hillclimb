# Teach Hillclimb

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

## Context

Readers need a way to try the method before deciding whether to adopt the scripts.

## Baseline

At `d7430ea` the notes example ends after three steps. It gives the reader no occasion to reject an inadequate
demonstration or coordinate a second attempt.

## Target

A developer can practice Hillclimb with their usual agent and tools, from one lost draft to a coordinated improvement
across devices.

## Acceptance criteria

- A reader can reproduce a failure, describe a useful issue without dictating the solution and recognize when the issue
  is resolved.
- The same reader can coordinate related work, reject a combined result, keep the target intact and accept a later
  demonstration.
- The documentation homepage leads separately to guided exercises and task-specific help.

## Verification

After reviewing the voice in the first batch, walk through both tutorials without copying the distribution. Ask the
reader to apply the two how-to guides to a different feature and explain what they would check themselves.

## Constraints

Keep using the notes application. Do not require the reader to install Hillclimb or learn the template format.

## Issues

- [Teach one improvement without installing Hillclimb](../issues/0022-teach-one-improvement-without-installing-hillclimb.md)
- [Teach coordination through a rejected result](../issues/0023-teach-coordination-through-a-rejected-result.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Keep Hillclimb a methodology](../../decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md)
- Project owner discussion on organizing human documentation by reader intent, using Diátaxis and progressive
  disclosure.

## Resolution

The [first tutorial](../../../docs/tutorials/your-first-improvement.md) reproduced an empty editor despite a passing
file check. The restart check exposed the failure and passed after a trial fix. In the
[second tutorial](../../../docs/tutorials/your-first-batch.md), replaying both connection orders showed why a discarded
copy returned and how to keep a newer edit safe. Neither exercise required Hillclimb. Titouan accepted the tutorials and
the guides to [writing an issue](../../../docs/how-to/write-an-issue.md) and
[coordinating a batch](../../../docs/how-to/coordinate-a-batch.md).

## Retrospective

Formatting removed the leading indentation from a Python fragment meant to go inside an existing block. A reader copying
it verbatim would have left the temporary directory before trying to reopen the note. We changed the instructions to
replace the whole block and ran the examples again from the formatted Markdown. For the installation guide, run the
published commands in order in a clean project after formatting.

The paper exercise let us isolate the moment a human should reject a result without first building a sync engine. It
demonstrates the decision, not the reliability of a real implementation. We also haven't observed a new reader applying
the guides to an unrelated feature. That's a useful next trial when someone adopts Hillclimb outside this repository.

## Log

### 2026-12-14

The [first exercise](../../../docs/tutorials/your-first-improvement.md) ran in a scratch directory. The
[second](../../../docs/tutorials/your-first-batch.md) was replayed as a model of two devices, including a new edit to a
discarded copy. Human review remains: try the guides on a different feature and decide whether the exercises teach
enough to proceed without our tools.

Titouan accepted this batch alongside [Explain Hillclimb](0006-explain-hillclimb.md).
