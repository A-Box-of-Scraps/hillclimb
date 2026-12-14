# Inspect integration readiness without changing Git state

- Status: resolved

## Problem

A developer cannot tell from the gate alone whether integration is needed,
whether a rebase is necessary or whether local work could affect verification.

## Goal

Inspect the current candidate and remote target without integrating anything.

## Acceptance criteria

- Resolve the recorded default branch of origin or an explicit target branch.
  Reject invalid or missing targets rather than creating a branch.
- A dry run identifies the source, target, commits, working tree state and
  ancestry when known. It does not update refs, run the gate or rebase.
- Reject staged, unstaged and untracked non-ignored changes for integration.
  Refuse unfinished Git operations.

## Verification

Compare refs, status and gate invocations before and after dry runs in a
disposable repository. Repeat with an explicit target and each kind of
uncommitted change.

## References

- [Gate context](../../../hillclimb/scripts/checks.py)
- Project owner discussion on integration mechanics, locking and retries.

## Resolution

The [landing command](../../../hillclimb/scripts/land.py) inspects the
remote tip without fetching it in dry-run mode. Tests confirmed unchanged
refs and no gate calls. A tip absent from local history is reported as
unknown rather than guessed. Dirty trees and an unfinished merge were rejected.
