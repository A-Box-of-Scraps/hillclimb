# Create a Markdown skeleton from a template

- Status: resolved

## Problem

Creating an issue by hand requires finding the next identifier, translating a title into a filename and copying the
right headings and defaults.

## Goal

A contributor can start a document from its template name and title without manually duplicating the template structure.

## Acceptance criteria

- `new.py issue "Recover offline drafts"` creates a file in the issue collection and reports its path. Run scripts with
  `uv run` from any working directory.
- Sequential names use the collection's highest existing ID plus one, starting at 0001, and a kebab-case slug. Research
  notes use a slug without an ID.
- Respect fixed paths. Support filename and subdirectory overrides within the template's allowed location. Never
  overwrite an existing file.
- Emit a title, required metadata and sections in template order. Apply static defaults and applicable conditions. Leave
  content for the author to supply.
- Omit optional elements, writing guidance and placeholders. Do not edit the board.

## Verification

In a temporary installation with issues 0001 and 0005, run the command above. Expect
`board/issues/0006-recover-offline-drafts.md`, status `open` and only Problem, Goal, Acceptance criteria, Verification
and References as sections.

Create a nested research note and a fixed-path project document. Repeat the fixed-path creation and try an override
outside the collection. Both attempts must fail without changing existing files.

## Dependencies

- [Load and validate templates](0001-validate-templates.md)

## References

- [Issue template](../../../hillclimb/templates/issue.yaml)
- [Research template](../../../hillclimb/templates/research.yaml)
- Project owner discussion on document creation and sequential naming.

## Resolution

[new.py](../../../hillclimb/scripts/new.py) creates skeletons from the shared rules. With issues 0001 and 0005 present,
the next issue was 0006 with only the open status and five required sections. Tests also covered nested notes, fixed
paths, conflicting IDs, directory escapes and overwrite protection.
