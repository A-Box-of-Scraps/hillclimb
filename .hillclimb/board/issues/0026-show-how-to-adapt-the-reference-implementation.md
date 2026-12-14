# Show how to adapt the reference implementation

- Status: open

## Problem

Changing a valid template can silently hide active work from the board. A reader needs to know how the pieces fit
together and how to verify their own changes.

## Goal

Help a reader change the implementation without mistaking its conventions for requirements of the methodology.

## Acceptance criteria

- The adaptation guide demonstrates a project-specific change and a check of the outcome, not just validation of the
  edited file.
- The document reference explains the six document types and lifecycles. The template reference covers discovery, names,
  fields, conditional requirements, links and validation limits.
- Point to authoritative examples instead of transcribing every field from YAML.

## Verification

Rename an active status in a disposable installation. Verify the documents, then check whether an affected batch is
actually visible to a human on the regenerated board.

## References

- [Decision on adaptation](../../decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md)
- Project owner discussion on human documentation, the value of reference material.
