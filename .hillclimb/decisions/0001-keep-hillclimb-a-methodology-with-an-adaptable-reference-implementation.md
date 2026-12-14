# Keep Hillclimb a methodology with an adaptable reference implementation

- Date: 2026-12-14
- Decided by: Titouan Réthoré

## Context

After making landing retries and Git targets configurable, we considered doing the same for the coordination board. The
board assumes particular status names, an assignment field and a layout. A project that changes its batch template can
produce valid batches that the board silently omits. Which parts of that behavior should Hillclimb prescribe?

## Decision

Preserve the purpose of human coordination while letting projects adapt how it works.

- An agent can resolve a standalone issue when the change has limited blast radius and the result is easy to verify. A
  human need not manage every such issue.
- When the combined outcome needs coordination or human judgment, group the issues into a batch. The batch is the unit a
  human takes responsibility for. A passing gate does not replace human acceptance of the outcome.
- The board makes that responsibility visible. A human should be able to see what needs attention, who owns it and what
  is blocked. The exact headings, grouping and layout are up to the project.

Treat the distributed scripts and templates as a reference implementation that projects can edit directly. Keep gate
policy and board presentation in Python. Do not introduce a board configuration schema or a plugin API for anticipated
variations.

## Rationale

Changing a retry delay is a routine adjustment to the same behavior. Changing how a team coordinates work may require
different behavior altogether. A project can ask an agent to adapt the Python and verify the result without waiting for
Hillclimb to support that particular workflow. A fixed set of options would limit those adaptations and require us to
maintain a second way to express behavior already clear in code.

## Consequences

- Favor TOML for routine operational settings, YAML templates for document structure and editable Python for behavior. A
  hardcoded value alone is not a reason to add a setting.
- Keep the implementation easy to read, change and test. Projects own their adaptations and must reconcile them with
  upstream changes when upgrading.
- Test the coordination outcome after adapting the board. For example, if a project renames a status, check that active
  batches still appear. A freshness check alone cannot catch an omission shared by the generator and validator.
- Documentation and skills should teach when to involve a human, why the practices matter and how to verify an
  adaptation. Present the shipped workflow as an example rather than a requirement.

## References

- Project owner discussion on board configuration, human responsibility and adapting Hillclimb with agents.
- [Project purpose and boundaries](../research/PROJECT.md)
- [Generate the coordination board](../board/issues/0006-generate-the-coordination-board.md)
- [Preserve consumer changes across an upgrade](../board/issues/0016-preserve-consumer-changes-across-an-upgrade.md)
- [Configure landing lock timeout and retries](../board/issues/0017-configure-landing-lock-timeout-and-retries.md)
