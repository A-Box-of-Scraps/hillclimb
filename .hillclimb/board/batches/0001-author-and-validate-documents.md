# Author and validate Hillclimb documents

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

## Context

We wrote Hillclimb's first documents by hand. The first users of the tools
will be contributors to this repository. They need to be able to change a
template and trust that document creation and validation agree about its meaning.

## Baseline

The templates and Markdown exist, but there is no creation or validation
command. Removing Verification from an issue currently goes undetected.

## Target

A contributor can go from a title to a complete, structurally valid document,
see what is missing along the way and catch mistakes before integration.

## Acceptance criteria

- The same templates drive creation and validation without a separate registry.
- A fresh skeleton with empty required sections fails with actionable errors.
  Completing it in ordinary Markdown makes it pass.
- A new requirement in a template affects both commands without editing Python.
- The full check passes on our own documents, detects broken relationships
  and leaves the working tree unchanged.

## Verification

1. In a disposable checkout, place the candidate templates and scripts alongside
   the existing documents under `.hillclimb/`.
2. Run `uv run .hillclimb/scripts/validate.py`. Expect a clean baseline.
3. Run `uv run .hillclimb/scripts/new.py issue "Recover offline drafts"`.
   Check the reported file, then run validation and inspect the missing content errors.
4. Fill the required sections. Include a custom section. Verify success, then
   mark the issue resolved without a resolution and verify failure.
5. Supply the resolution. Add a required section to the issue template and
   confirm the validator flags existing issues and the generator includes it
   in a new skeleton.
6. Restore the fixture. Break a batch link, confirm the diagnostic, repair the
   link and rerun the full check. Verify validation itself changed no files.

## Constraints

Develop the distributable files in `hillclimb/`. Use standalone, non-interactive
Python scripts with inline dependencies for `uv run`. Keep tests isolated from
the active project. Board generation and Git integration are separate work.

## Issues

- [Catch template mistakes](../issues/0001-validate-templates.md)
- [Create document skeletons](../issues/0002-create-document-skeletons.md)
- [Validate Markdown](../issues/0003-validate-markdown.md)
- [Check document references](../issues/0004-check-document-references.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Document templates](../../../hillclimb/templates/)
- Project owner discussion on bootstrapping Hillclimb through its own verification loop.

## Resolution

Contributors can now create a Markdown skeleton with `new.py` and check it
with `validate.py`. Both commands read the same templates. In the combined
trial, adding one required section to YAML changed both the generated skeleton
and the diagnostics for existing issues without a Python edit.

All seven project documents passed validation after the trial. Ruff,
BasedPyright and all 11 automated tests passed on the accepted revision,
`21f4546`.

## Retrospective

The original type check passed inside a temporary uv environment while Zed
reported missing imports. We had verified the scripts but missed the editor
workflow contributors use to change them.

`mise run setup` now builds a local environment from the scripts' inline
dependencies. The editor and `mise run check` share it. For future tooling
changes, test the contributor's entry point as well as the automated check.

## Log

### 2026-12-14

Ran the combined scenario in a disposable copy of the project. The initial
seven documents passed. A new issue exposed five empty sections, then passed
after completion. Marking it resolved without evidence required a Resolution.

Adding Evidence to the issue template affected both existing documents and
new skeletons. Breaking and restoring a batch link reproduced and cleared
the diagnostic. Validation left the files unchanged.

`mise run check` runs formatting, lint, type checks and the isolated CLI tests.
The batch is ready for human review.

After the editor setup and nesting changes, Titouan Réthoré approved the
batch. We reran the checks and fast-forwarded `main` to `21f4546`.
