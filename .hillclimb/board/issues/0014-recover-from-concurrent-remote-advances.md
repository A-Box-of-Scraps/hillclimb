# Recover from concurrent remote advances

- Status: resolved

## Problem

Local locks cannot coordinate separate clones. A competing push can make
the baseline obsolete while a gate is running.

## Goal

Preserve concurrent advances and reverify before landing on a new baseline.

## Acceptance criteria

- Retry only when the target advanced. Fetch again, rebase as needed and
  run a fresh gate on the new candidate before integration.
- Allow three retries with jitter around one, three and ten seconds. Do not
  hold the local lock while waiting.
- Stop on unrelated rejections, conflicts, failed gates and exhausted retries.
  Never overwrite a competing update.

## Verification

Push from a second clone while the first gate is running. Check both changes
survive and only the reverified candidate lands. Compare this with a rejecting
remote hook and simulate sustained contention.

## Dependencies

- [Land the verified commit](0012-land-only-the-verified-commit.md)
- [Serialize local worktrees](0013-serialize-landings-per-target-across-worktrees.md)

## References

- [Gate context](../../../hillclimb/scripts/checks.py)
- Project owner discussion on integration mechanics, locking and retries.

## Resolution

A competing clone advanced the remote during verification. The retry
rebased and passed against the new baseline. In a separate run, a failing
second gate left only the competing update on the remote. Repeated advances
stopped after four attempts. A rejecting server hook ran only once.
