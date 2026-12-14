# Establish Python formatting, linting and type checking

- Status: resolved

## Problem

The development environment pinned Python and uv but left formatting, linting and type checking to each contributor's
local setup.

## Goal

Contributors can run the same Python checks before submitting changes.

## Acceptance criteria

- Mise pins Ruff and BasedPyright alongside the development interpreter.
- Ruff uses tabs with a visual width of 4, a line length of 120 and the additional lint rules I, EXE and SIM117. It
  excludes `target`.
- BasedPyright reports incompatible return types.

## Verification

Run `mise exec -- ruff format --check .`, `mise exec -- ruff check .` and `mise exec -- basedpyright`. In a temporary
Python file, format a function indented with spaces and inspect its indentation. Check that unsorted imports and a
return value incompatible with its annotation produce diagnostics.

## References

- [Pinned development tools](../../../mise.toml)
- [Ruff settings](../../../ruff.toml)
- [BasedPyright settings](../../../pyrightconfig.json)
- Project owner discussion on Python tooling and formatting preferences.

## Resolution

The repository checks passed. Since there were no Python sources yet, we also tested a temporary function. Ruff replaced
the four-space indent with a tab and flagged unsorted imports with I001. BasedPyright accepted the correct return
annotation and rejected an integer returned as a string.
