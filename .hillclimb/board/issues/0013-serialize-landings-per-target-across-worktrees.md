# Serialize landings per target across worktrees

- Status: resolved

## Problem

Agents in separate worktrees of one repository can perform expensive
verification against the same target at the same time.

## Goal

Serialize integration attempts for each target without blocking unrelated work.

## Acceptance criteria

- Worktrees share a bounded operating-system lock per target, acquired before
  fetching and held through verification and push.
- Report a timeout clearly. Release the lock on success, failure and interruption.
- Other targets can proceed independently.

## Verification

Pause a gate in one worktree. Attempt the same target and a different target
from other worktrees. Check which gates run before release, then check the
resulting history. Exercise failures and lock timeout.

## Dependencies

- [Land the verified commit](0012-land-only-the-verified-commit.md)

## References

- [Gate context](../../../hillclimb/scripts/checks.py)
- Project owner discussion on integration mechanics, locking and retries.

## Resolution

A per-target file lock in the shared Git directory covers the fetch,
verification and push. A second worktree timed out on the occupied target
without running a gate, landed on another target before the first finished
and then integrated against the first worktree's commit.
