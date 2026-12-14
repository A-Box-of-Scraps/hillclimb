# Teach Hillclimb

- Status: open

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
