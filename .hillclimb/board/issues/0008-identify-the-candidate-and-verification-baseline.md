# Identify the candidate and verification baseline

- Status: resolved

## Problem

The repository checks run without identifying the revision being evaluated or the target it will join. A comparison can
silently use a stale local branch.

## Goal

Give the gate an explicit repository, source, target and pair of commit IDs.

## Acceptance criteria

- Default to the remote's recorded default branch. Support an explicit `--target`, preferring a remote-tracking branch
  over a stale local copy.
- Identify the working revision even on detached HEAD. Indicate uncommitted changes instead of treating a development
  check as proof about HEAD alone.
- Use locally available Git information. Fail clearly when a baseline cannot be established. Do not fetch, switch
  branches or change history.

## Verification

In a disposable repository, use a non-main default branch, a stale local target and an explicit batch target. Compare
reported IDs to Git. Try an unknown target and check that no project checks run.

## References

- Project owner discussion on Git context for the gate and future landing process.
- [Project boundaries](../../research/PROJECT.md)

## Resolution

The [gate helper](../../../hillclimb/scripts/checks.py) supplies the Git context to project checks. The disposable
repository used `trunk` as its default, selected a remote-tracking batch over a stale local copy, and identified a
detached HEAD. An unknown target stopped before checks ran.
