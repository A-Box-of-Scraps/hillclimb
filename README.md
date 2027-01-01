# Hillclimb

[![GitHub repository](https://img.shields.io/badge/GitHub-hillclimb-BC602B?style=for-the-badge&labelColor=555555&logo=github)](https://github.com/A-Box-of-Scraps/hillclimb)
[![MIT license](https://img.shields.io/badge/license-MIT-55AAFF?style=for-the-badge&labelColor=555555&logo=spdx)](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/LICENSE)
[![CI status](https://img.shields.io/github/actions/workflow/status/A-Box-of-Scraps/hillclimb/CI.yml?style=for-the-badge&labelColor=555555&logo=githubactions&label=CI)](https://github.com/A-Box-of-Scraps/hillclimb/actions/workflows/CI.yml)

> One verified improvement at a time.

We can get five AI agents to work in parallel. We're still trying to figure out how to review five diffs in parallel
with the one head we've got.

Hillclimb is a way for humans and agents to work together when we can check the results quickly and reliably. The idea
is to spend our attention on **whether the project got better** and give the agents a good way to find out for
themselves when it didn't.

## Where the hell is my paragraph?

You're on a train with no internet. You've spent half an hour getting a paragraph just right in your _(extremely cool)_
notes app. You quit the app, open it again and find yourself staring at an empty page.

Back at your desk, you're about to ask an agent to implement offline storage. Try this instead:

1. **Reproduce the pain.** Disconnect, write a note, quit the app and reopen it. Is the exact text still there?
2. **Give the agent the problem and the check.** Let it figure out how to keep the text. If it comes back with a passing
   storage test and an empty editor, send it back.
3. **Keep the improvement.** Once the text survives, keep a check that will catch it disappearing again. The next change
   has to preserve that paragraph too.

Now edit the same note on two devices while they're offline. Reconnect them.

Ah.

## Pick a harder problem

An agent can handle a small, well-understood **issue** on its own. Keeping both devices in sync without losing anybody's
work might take several issues, several agents and some decidedly human opinions about what should happen when two edits
disagree.

We group that work into a **batch**. Agents can explore different approaches in parallel. We integrate one verified
change at a time. A human tries the combined result and decides whether to accept it. Every issue can be resolved and
the answer can still be **no**.

[Why we'd like a much harder job](docs/explanation/philosophy.md) explains what we delegate and what we keep.

## Hillclimb in practice

[Try your first improvement](docs/tutorials/your-first-improvement.md) or [browse the documentation](docs/README.md).

You don't need our tools to try this. If you'd like a working starting point, take
[our scripts and templates](hillclimb/) and change them to suit your project.

We use Hillclimb to build Hillclimb. Browse [issues](.hillclimb/board/issues/) and [batches](.hillclimb/board/batches/),
or see
[how we checked that another project could actually use it](.hillclimb/board/batches/0005-validate-hillclimb-v1.md).

## For agents

- [Install or upgrade Hillclimb](skills/install-hillclimb/SKILL.md)
- [Work on a Hillclimb project](skills/use-hillclimb/SKILL.md)

---

[Changelog](CHANGELOG.md) · [MIT License](LICENSE) · A Box of Scraps
