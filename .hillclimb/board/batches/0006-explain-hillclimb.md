# Explain Hillclimb

- Status: open
- Responsible: Titouan Réthoré

## Context

Developers who already use agents can produce changes faster than they can decide which ones to keep. They should be
able to judge whether Hillclimb helps before learning any of our commands.

## Baseline

At `d7430ea` the README gives a brief notes example. The rationale for delegating work, protecting the baseline and
reserving acceptance for a human is scattered across working records. There is no human documentation homepage.

## Target

A newcomer can explain Hillclimb, recognize where it helps and decide when it would be a poor fit.

## Acceptance criteria

- The first two minutes give a useful answer to someone whose agents are finishing work faster than they can review it.
- A reader can explain why a batch can fail after every issue passes, what a human should examine and how to improve the
  next attempt.
- A reader can find the relevant explanation without a prescribed reading order. The owner recognizes our voice and
  agrees with the position taken.

## Verification

Compare the introduction with `d7430ea`. Ask a reader to explain what to do about a lost note, then challenge them with
a passing check and an unsatisfactory result. Follow the links to the deeper explanations and review the reasoning with
the owner.

## Constraints

Review the root README and philosophy article together before writing the homepage and remaining explanations. Use
first-person plural, concrete examples and humor that helps the argument. Keep the methodology independent of
installation.

## Issues

- [Introduce Hillclimb in our own voice](../issues/0018-introduce-hillclimb-in-our-own-voice.md)
- [Help readers find the right explanation](../issues/0019-help-readers-find-the-right-explanation.md)
- [Explain what deserves human attention](../issues/0020-explain-what-deserves-human-attention.md)
- [Explain how to tell whether a change helped](../issues/0021-explain-how-to-tell-whether-a-change-helped.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Keep Hillclimb a methodology](../../decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md)
- Project owner discussion on organizing human documentation by reader intent, using Diátaxis and progressive
  disclosure.
