# Verify candidates

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

## Context

The project needs fast feedback while editing and an executable acceptance
decision that the landing procedure can consume later.

## Baseline

At `0d616aa`, `mise run check` exercises this repository, but the distributed
scripts provide no gate, target selection or notice of changed checks.

## Target

A consumer can decide whether a candidate passes against a known target
with one command and adapt that policy by editing Python.

## Acceptance criteria

- The same entry point works for an ordinary issue and a batch target.
- The output identifies the candidate and baseline, highlights verification
  changes and explains failing checks. Exit status reflects the policy.
- Our own installation uses the gate for the existing repository checks.

## Verification

In a disposable Git repository, run the distributed example with a valid
project. Edit the gate to introduce two failures, make a later check succeed
and verify all three outcomes against a batch target. Restore a passing
policy. Confirm the branch and commit have not moved. Run Hillclimb's own gate.

## Constraints

Keep policy in consumer-owned Python. No integration lock, rebase, push,
automated human approval or built-in LLM client belongs in this batch.

## Issues

- [Identify the candidate and baseline](../issues/0008-identify-the-candidate-and-verification-baseline.md)
- [Run editable project checks](../issues/0009-run-project-checks-through-an-editable-gate.md)
- [Surface verification changes](../issues/0010-surface-changes-to-verification-rules.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Existing checks](../../../mise.toml)
- Project owner discussion on the gate contract.

## Resolution

Titouan Réthoré accepted the gate at `0e94c52`. The distributed example
validates Hillclimb documents. This repository's policy runs all seven
checks through the same entry point, including 20 automated tests.

The disposable trial confirmed that an explicit target selects the requested
baseline and that independent checks still run after a failure. The gate
reported the changed policy before running it and returned a non-zero status
until the failures were corrected.

## Retrospective

The trial caught two failures in one pass. Keep independent checks running
after a failure, but skip work that cannot run without a failed prerequisite.

The development gate can pass with uncommitted changes. That result describes
the working tree, not necessarily the commit printed in the report. When we
add landing, start from a clean tree, rerun the gate after a rebase and
verify that HEAD and the working tree still match the tested candidate
before pushing.

## Log

### 2026-12-14

Ran the distributed example in a disposable repository using `trunk` as
the default branch. Against an explicit batch target, an uncommitted policy
edit appeared in the review notice. The two deliberate failures and the
passing document check all ran. Restoring the policy produced a clean pass
without changing the branch, HEAD or working tree.

Installed the helper from `bdec203` on this branch and customized the
[project gate](../../scripts/gate.py). The original repository checks passed
before the switch. All seven gate steps passed after it, including 20 tests.

Titouan Réthoré approved the batch for integration into `main`.
