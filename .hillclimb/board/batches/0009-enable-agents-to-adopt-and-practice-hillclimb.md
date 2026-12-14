# Enable agents to adopt and practice Hillclimb

- Status: accepted
- Responsible: Titouan Réthoré
- Accepted by: Titouan Réthoré
- Accepted on: 2026-12-14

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

## Resolution

Titouan accepted the [installation skill](../../../skills/install-hillclimb/SKILL.md) and
[working skill](../../../skills/use-hillclimb/SKILL.md). The README points to both. Our
[project instructions](../../../AGENTS.md) now point directly to the working skill. The batch and issue templates both
use the numbered document stem for branch names.

In the disposable project, the custom gate rejected an incomplete speech and still caught the defect after an upgrade.
Without the scripts, the restart check exposed the missing paragraph and the two-device exercise gave the human a reason
to reject a batch despite passing issue checks.

## Retrospective

We nearly shipped instructions for adding a skill pointer to other projects without adding one to our own. The README
helps someone who comes looking for Hillclimb. A fresh agent working on an unrelated task is much more likely to start
with the project's instructions. A short link there closes that gap without maintaining another copy of the skill.

Checking frontmatter and rehearsing the commands established that the instructions are usable. It didn't establish that
an agent will select them at the right moment. In the next adoption trial, start a fresh session with an ordinary bug
report and no mention of Hillclimb. Observe whether the agent finds the local policy, reproduces the failure and
respects the user's limits on publishing. Then ask for an upgrade explicitly and check that it switches to the
installation instructions.

## Log

### 2026-12-14

Published the plan in `60088c3` and used the batch's numbered document stem for the working branch. The
[README](../../../README.md#for-agents) links to the two standalone skills. Both have valid frontmatter and their GitHub
documentation links resolve against the locally recorded upstream HEAD.

Titouan requested the local skill pointer in `AGENTS.md` and accepted the batch after it was added.
