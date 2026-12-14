# Validate Hillclimb V1

- Status: open
- Responsible: Titouan Réthoré

## Context

Hillclimb has used its own tools incrementally. A new consumer should be
able to adopt the same workflow without inheriting our repository or losing
its own verification policy on upgrade.

## Baseline

At `f8d5177` the project's gate covers 33 tests and we have landed one batch
using Hillclimb. A fresh consumer workflow and an upgrade from a customized
earlier snapshot have not been tested together.

## Target

Demonstrate a verifiable improvement in an independent repository, both
after a fresh installation and after an upgrade.

## Acceptance criteria

- Each route ends with a clean checkout and a verified remote commit.
- The consumer's checks reject incorrect work, including after the upgrade.
- The self-hosted installation has an identifiable upstream baseline and
  intentional differences. No custom policy is silently replaced.

## Verification

Run the fresh workflow in a disposable clone. Independently rehearse the
upgrade from the pre-landing revision using the same acceptance
scenario. Check the delivered result, verification evidence and board from
the remote's perspective. Run our own gate and review what the five batches
taught us about the process.

## Constraints

Use disposable remotes for trials. Do not publish a release or introduce
skills, an installation CLI or a configuration system.

## Issues

- [Verify a fresh consumer workflow](../issues/0015-verify-a-fresh-consumer-workflow.md)
- [Preserve consumer changes across an upgrade](../issues/0016-preserve-consumer-changes-across-an-upgrade.md)

## References

- [Project purpose](../../research/PROJECT.md)
- [Integration retrospective](0004-land-verified-candidates.md)
- [Installed revision](../../metadata.yaml)

## Retrospective

### What the five batches demonstrated

- The prime table passed structural validation with a missing prime. Only
  the consumer's independent check caught the error. A new project needs
  at least one check of its actual outcome before relying on the gate.
- Generating the board removed the need to maintain assignments twice.
  Checking the generated file caught a stale assignment on acceptance.
- A competing writer exposed a failure that a single checkout could not.
  Keep the independent-clone test alongside the faster local checks.
- The recorded revision distinguished upstream changes from consumer edits.
  This upgrade had no overlapping edits. It does not establish that a
  conflicting customization can be merged automatically.

### What remains unproven

These trials verify the mechanics. They do not measure whether Hillclimb
saves human review time or improves work quality across real projects.
On the next adoption, record which checks catch mistakes and which steps
require human intervention before adding more process.

## Log

### 2026-12-14

Ran the fresh workflow and rehearsal from an older installation against
separate local bare remotes. In both cases the corrected issue and batch
commits matched the gate output and the delivered result passed in a new
clone. The fresh workflow now runs in the regular test suite. The historical
upgrade remains a manual trial so the suite does not require full Git history.
