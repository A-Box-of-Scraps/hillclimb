# Adopt Hillclimb

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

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

## Resolution

Titouan accepted the five adoption guides and five reference pages. In the
[landing rehearsal](../../../docs/how-to/land-a-change.md), the gate rejected the incomplete speech without moving
either remote branch. After we restored the toast, the verified commit reached `stage/rehearsal` and `stage/main` stayed
put.

The [upgrade trial](../issues/0024-help-a-project-install-and-upgrade-hillclimb.md) preserved seven local files byte for
byte. More importantly, the customized gate still rejected a missing toast and the template still rejected an obsolete
status.

## Retrospective

We renamed an active status, regenerated the board and got a clean validation result. The batch had vanished. The
generator and the freshness check share a renderer, so they agreed perfectly about the wrong answer. Looking for the
batch by name caught what a second run of the validator couldn't. Keep that independent observation in the
[adaptation guide](../../../docs/how-to/adapt-hillclimb.md) and in any future agent skill that changes the board.

Trying the installation commands against an older revision exposed a second assumption: the distribution files could be
identical while the license at the repository root differed. When rehearsing an upgrade, check the whole set of files
the instructions depend on, not just the scripts being replaced.

We ran the formatted examples in disposable repositories. That established what the commands do. We haven't watched a
first-time user decide which files to keep when local and upstream edits overlap. Ask the next adopter to talk through
that choice before applying the patch.

## Log

### 2026-12-14

The [documentation homepage](../../../docs/README.md) now leads to the five adoption guides and five reference pages.
The command trials used formatted examples and local Git clones, not a hosted remote. The pinned revision `37e42a5`
predates the root license. We rehearsed the upgrade from `5aed993`, which contains the same distribution plus a root
license, and documented the difference.

Titouan accepted the batch and asked us to record the retrospective.
