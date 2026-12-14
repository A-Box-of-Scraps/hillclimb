# Adopt Hillclimb

- Status: open

## Context

After trying the methodology, a developer may want our working tools without importing our project history or giving up
their own verification policy.

## Baseline

The distribution, its example configuration and integration tests exist at `d7430ea`. Using them in another project
still requires reconstructing the installation and upgrade process from code and internal records.

## Target

A reader can independently install, operate, change and upgrade the distributed implementation in an existing
repository.

## Acceptance criteria

- Starting from the documentation homepage, a reader can set up a clean installation, reject broken work and land a
  verified change on the intended target.
- The reader can adapt the documents and checks and retain those changes on upgrade.
- Task guides and lookup material are independently usable. Examples match the distribution, including differences from
  our pinned installation.

## Verification

After the teaching walkthrough, give a reader a disposable repository and remote. Follow only the published instructions
from installation through a failed check, a successful landing and an upgrade. Inspect the final history and retained
customizations.

## Constraints

Keep installation simple. Do not build an installer, skills or new implementation features as part of this batch.

## Issues

- [Help a project install and upgrade Hillclimb](../issues/0024-help-a-project-install-and-upgrade-hillclimb.md)
- [Guide a reader through verification and landing](../issues/0025-guide-a-reader-through-verification-and-landing.md)
- [Show how to adapt the reference implementation](../issues/0026-show-how-to-adapt-the-reference-implementation.md)

## References

- [Project purpose and boundaries](../../research/PROJECT.md)
- [Keep Hillclimb a methodology](../../decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md)
- Project owner discussion on organizing human documentation by reader intent, using Diátaxis and progressive
  disclosure.
