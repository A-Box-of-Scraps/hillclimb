# Enable agents to adopt and practice Hillclimb

- Status: open
- Responsible: Titouan Réthoré

## Context

The human guides explain why we work this way. An agent needs a shorter entry point that helps it act without reading
the whole manual or taking decisions away from the human.

## Baseline

At `49a9e6c` the repository has human documentation and a working distribution, but no skills. The issue template
recommends the document stem for branches while the batch template suggests only a name.

## Target

A developer can point an agent to Hillclimb for installation or upgrade, then start a fresh conversation in their
project and get an independently verified improvement under their own delegation policy.

## Acceptance criteria

- Two concise skills are discoverable from the README. Installation requires a request. Ordinary Hillclimb work does not
  require the user to repeat the methodology.
- A project can retain local adaptations, choose its own Git authority and use the methodology without installing the
  scripts.
- The agent can show what improved, explain what remains uncertain and ask a human to decide whether to accept a batch.

## Verification

Start at the README. Rehearse the two skills against a disposable project and check the resulting files and behavior.
Compare the instructions against a project without the distribution and a rejected batch demonstration. Review the
skills together for discoverability, accuracy and unnecessary text.

## Constraints

Keep both skills in a top-level `skills/` directory, independent of any particular agent or skill manager. No bundled
installer, additional skills or duplicated manual. Use GitHub `HEAD` links for optional depth.

## Issues

- [Install and upgrade Hillclimb through an agent skill](../issues/0027-install-and-upgrade-hillclimb-through-an-agent-skill.md)
- [Practice Hillclimb through an agent skill](../issues/0028-practice-hillclimb-through-an-agent-skill.md)

## References

- [Human documentation](../../../docs/README.md)
- [Adopt Hillclimb](0008-adopt-hillclimb.md)
- Project owner discussion on the two skills, activation conditions and agent autonomy.
