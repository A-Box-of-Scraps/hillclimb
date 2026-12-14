# Run project checks through an editable gate

- Status: resolved

## Problem

Our checks live in a repository-specific task. A new consumer has no
standard entry point to declare and evaluate its own acceptance policy.

## Goal

Run project-defined checks through a small, editable Python gate.

## Acceptance criteria

- `uv run .hillclimb/scripts/gate.py` runs from any working directory.
  The distributed example checks Hillclimb documents.
- Project code can run external commands and evaluate Python conditions.
  No model provider, test runner or configuration language is required.
- Report independent failures together, including commands that cannot start.
  Return zero on success and non-zero on failure. Write no reports by default.
- Hillclimb's own gate retains formatting, lint, both type checks, document
  validation and the isolated tests.

## Verification

Use a disposable installation to add two failing checks and a later
successful one. Confirm all outcomes appear and the process fails. Repair
the checks, rerun and verify success. Run the project's own gate as well.

## Dependencies

- [Git context](0008-identify-the-candidate-and-verification-baseline.md)

## References

- [Existing development checks](../../../mise.toml)
- Project owner discussion on consumer-owned verification policy.

## Resolution

The [distributed example](../../../hillclimb/scripts/gate.py) verifies the
consumer's documents. The [installed project gate](../../scripts/gate.py)
also runs the repository checks. `mise run check` delegates to this policy.

A failing command, a failed Python condition and an unavailable executable
all appeared in one run. A subsequent command still ran. Restoring the
passing policy returned zero.
