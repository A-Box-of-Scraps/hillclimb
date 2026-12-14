# Install and upgrade Hillclimb through an agent skill

- Status: resolved

## Problem

A developer can point an agent to this repository, but the agent has to reconstruct onboarding from several human
guides. Copying our installation instead of the distribution brings along the wrong project. Copying over an existing
installation can erase its verification policy.

## Goal

A user can explicitly ask an agent to install or upgrade Hillclimb and get a working, project-specific installation.

## Acceptance criteria

- The root README links to a portable `skills/install-hillclimb/SKILL.md` that activates on request, not during ordinary
  project work.
- For a new installation, inspect the project, clarify consequential choices with the human, record provenance and
  establish a useful project brief and gate. Offer a minimal addition to existing agent instructions.
- For an upgrade, compare the installed baseline, local edits and candidate. Protect customizations and authored
  documents, surface overlaps and verify retained behavior before recording the new revision.

## Verification

Read the skill from the README as an agent with no prior conversation. Rehearse a fresh installation and an upgrade in a
disposable repository. Check that the selected project check rejects a known failure and that customizations survive the
upgrade. Check the frontmatter and linked guidance.

## References

- [Installation guide](../../../docs/how-to/install-hillclimb.md)
- [Upgrade guide](../../../docs/how-to/upgrade-hillclimb.md)
- [Adoption retrospective](../batches/0008-adopt-hillclimb.md#retrospective)
- Project owner discussion on explicit activation and project-specific onboarding.

## Resolution

The [installation skill](../../../skills/install-hillclimb/SKILL.md) is linked from the README and limits activation to
explicit requests. We checked its frontmatter and upstream links and rehearsed the linked guides in disposable projects.
The custom gate rejected an incomplete speech. The comparison exposed an overlapping change before patching. The upgrade
from `5aed993` to `60088c3` preserved seven local files byte for byte, and both the gate and customized template still
caught deliberate failures.
