# Practice Hillclimb through an agent skill

- Status: resolved

## Problem

An agent can run our commands without understanding when to investigate, what to verify or which decisions belong to a
human. Projects that use the method without the scripts need the same guidance.

## Goal

An agent entering a Hillclimb project can pursue a verified improvement without depending on this repository's
implementation or conversation history.

## Acceptance criteria

- The root README links to a portable `skills/use-hillclimb/SKILL.md` for work in a Hillclimb project. Read local
  instructions and relevant records before consulting upstream material.
- Distinguish an independently verifiable issue from a human-owned batch. Cover scope, feedback, integration authority,
  acceptance, retrospectives and knowledge worth preserving.
- Honor project conventions. Otherwise use the numbered document stem for both issue and batch branches. Align the
  shipped templates, coordination guide and skill.
- Keep the essential instructions usable offline. Link to deeper GitHub documentation at `HEAD` without requiring
  another skill.

## Verification

Check the frontmatter, links and branch examples. Walk through a standalone fix without the scripts and a coordinated
change where every check passes but the combined result disappoints. Verify that the instructions neither assume
permission to publish nor let an agent accept a batch.

## References

- [Methodology and implementation](../../decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md)
- [Human attention](../../../docs/explanation/human-attention.md)
- [Coordinate a batch](../../../docs/how-to/coordinate-a-batch.md)
- Project owner discussion on agent initiative, delegation and numbered branch names.

## Resolution

The [working skill](../../../skills/use-hillclimb/SKILL.md) separates delegated issue work from human acceptance.
Checked its frontmatter and links, and compared the two valid branch examples with the guide and both template sets.
Replayed the [lost paragraph](../../../docs/tutorials/your-first-improvement.md) without installing Hillclimb. In the
[batch exercise](../../../docs/tutorials/your-first-batch.md), both individual checks passed but a discarded copy
returned. The skill calls for a human decision and keeps rejected work open.
