# Explain what deserves human attention

- Status: resolved

## Problem

The templates say who accepts a batch. They don't explain why a person might ignore most of a diff yet scrutinize a
single test or reject a working result.

## Goal

Help a developer decide what to delegate, when to coordinate and what knowledge to keep outside an agent conversation.

## Acceptance criteria

- The explanations of issues and batches, human attention and project knowledge distinguish independent work from a
  combined outcome a human owns.
- A reader can explain when to inspect a demonstration, a test or a design choice, and what the board tells them.
- Contrast a current architecture description, a useful negative finding and a lasting decision. Explain when no
  document is justified.

## Verification

Give a reader a lost draft, a risky synchronization change and an abandoned storage experiment. Ask what to assign, what
to review and what the next contributor needs to know.

## References

- [Division of responsibilities](../../decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md)
- Project owner discussion on human documentation, human responsibility.

## Resolution

[Human attention](../../../docs/explanation/human-attention.md) contrasts a rename with a one-line privacy decision.
[Issues and batches](../../../docs/explanation/issues-and-batches.md) follows the lost draft to a combined
demonstration. [Project knowledge](../../../docs/explanation/project-knowledge.md) separates an abandoned storage
experiment from a decision and a map of the current design.
