# Land verified candidates

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

## Context

Independent contributors can finish at the same time. Their changes must
be checked against the baseline that actually receives them.

## Baseline

At `c9ab0ba` the gate reports a candidate and target. Fetching, rebasing,
verifying and pushing in the right order are still manual.

## Target

Land a committed candidate with one command while preserving the other
contributors' work and the evidence that the final revision passed.

## Acceptance criteria

- Competing contributors can land independent changes on the same target
  without losing either change. Each successful push uses the gated commit.
- A stale candidate cannot land on the strength of an earlier gate.
- Dirty, conflicting or rejected work cannot advance the target.
- Inspection and repeated integration do not create extra work or change history.

## Verification

Race linked worktrees and independent clones against disposable bare remotes.
Record the candidate and target at each gate. Compare these with the remote
history and file contents after integration. Repeat with a failing gate after
a competing push. Check the project's real branch with dry run only.

## Constraints

Keep acceptance policy in the gate. No force integration, automatic conflict
resolution, branch cleanup or external coordination service.

## Issues

- [Inspect readiness](../issues/0011-inspect-integration-readiness-without-changing-git-state.md)
- [Land the verified commit](../issues/0012-land-only-the-verified-commit.md)
- [Serialize local worktrees](../issues/0013-serialize-landings-per-target-across-worktrees.md)
- [Recover from remote races](../issues/0014-recover-from-concurrent-remote-advances.md)

## References

- [Gate acceptance and retrospective](0003-verify-candidates.md)
- [Project boundaries](../../research/PROJECT.md)
- Project owner discussion on sequential integration per target.

## Resolution

Titouan Réthoré accepted the installed landing command at `010175f`. All
seven gate checks passed, including 33 tests. In the successful race, both
changes survived and the remote tip matched the reverified commit. When
reverification failed, the competing commit remained the remote tip.

The dry run against `origin/main` confirmed a clean candidate that needed
no rebase. Repeating a completed landing in the disposable repository skipped
the gate and left history unchanged.

## Retrospective

The local lock saved duplicate work, but only the independent-clone trial
tested what happens when another writer bypasses that lock. Keep both trials:
a worktree test cannot establish that the remote update is safe.

The fresh installation also caught a cache problem hidden by this project's
ignore rules. For the next batch, test installation and upgrades in a clean
consumer repository with its own gate and no inherited developer settings.

## Log

### 2026-12-14

A fresh test installation appeared dirty before any work: importing Python
modules created untracked bytecode. The distribution now ignores only the
scripts' own cache without weakening the repository cleanliness check.

A normal fast-forward check alone would miss a move to an intermediate
commit in the candidate's history. The push checks ancestry and uses an
explicit Git lease tied to the fetched SHA. A test advanced the target to
such an intermediate commit during the gate. The second verification failed,
and the remote stayed at the intermediate commit.

Exercised the distributed gate and landing command against a disposable
bare remote. Compared the final remote SHA and parent with the verification
output and checked both contributors' files.

Titouan Réthoré approved integration into `main` using the installed command.
