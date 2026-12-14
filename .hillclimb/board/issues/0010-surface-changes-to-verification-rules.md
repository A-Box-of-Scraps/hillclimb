# Surface changes to verification rules

- Status: resolved

## Problem

A candidate can pass after changing the very checks used to evaluate it.
Reviewers need to see those changes when interpreting the result.

## Goal

Draw attention to changes in verification without preventing legitimate
improvements to the gate.

## Acceptance criteria

- Surface changed verification paths before executing checks. Include
  committed, staged, unstaged, deleted and new non-ignored files.
- Cover installed scripts and templates by default. Allow a project to
  identify additional paths without modifying shared code.
- Do not turn the notice into an automatic rejection, print file contents
  or list unrelated files as verification changes.

## Verification

Change a verifier on a branch, delete another, add a new untracked check
and edit an unrelated file. Inspect the notice and exit status. Repeat with
no verification changes.

## Dependencies

- [Git context](0008-identify-the-candidate-and-verification-baseline.md)

## References

- Project owner discussion on independent review and changes to the verifier.
- [Project principles](../../research/PROJECT.md)

## Resolution

The [gate helper](../../../hillclimb/scripts/checks.py) reports verification
paths before running the policy. Tests covered a committed policy change,
a staged configuration file, a deleted template and an untracked test.
The gate still passed when the checks succeeded.
