# Configure landing lock timeout and retries

- Status: resolved

## Problem

The landing script hardcodes how long to wait for another worktree and how often to retry a competing remote advance.
Projects with different gate durations or contention levels have to edit the distributed script to tune those waits.

## Goal

Let a project configure landing waits in an optional, project-owned `.hillclimb/config.toml`.

## Acceptance criteria

- Missing files, empty files and omitted settings preserve the existing defaults shown below.
- Read the installed project's configuration regardless of the caller's working directory. Apply it once per invocation.
- Accept a positive lock timeout, non-negative retry delays and fractional jitter from zero to one. Accept finite
  numbers only. Each delay permits one retry. An empty list disables retries.
- Reject malformed TOML, unknown settings and invalid values with a diagnostic before integration, including on dry
  runs.
- Preserve the existing rules for locking, retry eligibility, verification and pushing.

```toml
[land]
lock_timeout_seconds = 600
retry_delays_seconds = [1, 3, 10]
retry_jitter = 0.2
```

## Verification

Run the landing tests against disposable repositories. Exercise lock contention across worktrees and competing pushes
from another clone. Check retry counts, delays, failure diagnostics and the final remote history.

## Constraints

Keep gate policy and Git target selection unchanged. Do not require additional runtime dependencies.

## References

- [Landing script](../../../hillclimb/scripts/land.py)
- [Serialize landings per target across worktrees](0013-serialize-landings-per-target-across-worktrees.md)
- [Recover from concurrent remote advances](0014-recover-from-concurrent-remote-advances.md)
- Project owner discussion on project configuration and landing retries.

## Resolution

The distributed landing script now reads and validates the optional TOML file before inspecting or integrating a
candidate. Existing installations need no config file. Gate policy and the repository's pinned installation are
unchanged.

Before the change, an empty retry list still allowed a retry and push. The same test now stops after one attempt and
leaves the competing update intact. A two-delay schedule ran three gates against distinct baselines. A linked worktree
timed out after a configured 0.1-second lock wait while another target remained available. All 16 landing tests passed.
