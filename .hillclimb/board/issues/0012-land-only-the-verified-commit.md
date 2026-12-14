# Land only the verified commit

- Status: resolved

## Problem

A developer can run a successful gate on one revision, then rebase or
commit more changes and push a revision that never passed.

## Goal

Fast-forward an existing remote target to exactly the verified commit.

## Acceptance criteria

- Fetch the target. An already integrated candidate succeeds without another gate.
- Rebase a diverged candidate onto the target before verification. Stop on
  conflicts and leave resolution to the contributor.
- Invoke the installed gate for the correct target. Reject a failing gate,
  changed HEAD or dirty result. Push only the checked commit.
- Do not create a commit for pending work, squash, delete branches, overwrite
  remote history or move a separate local target branch.

## Verification

Compare the SHA observed by a recording gate with the remote tip. Test
fast-forward, divergence, conflict, failed verification, gate mutations
and an already integrated candidate.

## Dependencies

- [Inspect readiness](0011-inspect-integration-readiness-without-changing-git-state.md)

## References

- [Gate context](../../../hillclimb/scripts/checks.py)
- Project owner discussion on integration mechanics, locking and retries.

## Resolution

The candidate is checked before and after the gate. The push names the
verified SHA, requires the fetched baseline to be its ancestor and pins
the expected remote tip. A target deleted during verification was not recreated.

The disposable trial preserved both contributors' files after rebase. The
remote tip matched the gated SHA, the separate local target did not move
and a repeated invocation skipped the gate. Conflicts, a failing gate and
mutations of HEAD or tracked files stopped integration.
