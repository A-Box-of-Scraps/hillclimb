# Explain Hillclimb

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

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

## Resolution

The [README](../../../README.md) now leads from a lost paragraph to the question of who decides whether a fix is good
enough. The [documentation homepage](../../../docs/README.md) gives readers a direct route to each of seven explanations
without requiring them to install Hillclimb. Titouan approved the two writing samples first and then accepted the
complete set.

## Retrospective

The most useful feedback on our writing was about the wedding speech. The app preserves every edit and produces a
thoroughly unusable notebook. The owner picked out that scene when approving the samples. We could then reuse the
dilemma in [a teaching exercise](../../../docs/tutorials/your-first-batch.md) where the reader gets to say no.

Reviewing two pages early gave us a concrete example of what to keep. For the adoption guides, review one complete task
before repeating its structure across the rest. We checked every local link, but a working link doesn't tell us whether
a newcomer knows which one to follow. Ask the next first-time reader to start at the README and find out why a passing
gate can still lead to rejection.

## Log

### 2026-12-14

The owner approved the README and philosophy samples in `208030e`. The [documentation homepage](../../../docs/README.md)
and remaining explanations are ready for a combined reading. Check whether the argument still works for someone
unfamiliar with the scripts.

Titouan accepted this batch alongside [Teach Hillclimb](0007-teach-hillclimb.md).
