# Hillclimb

An agent says it fixed the bug. **How would you know?**

Try the thing that hurt on the old version. Give the agent the problem and a way to recognize a better result. Try it
again on the candidate. Keep the improvement, along with a check that tells the next contributor if they've broken it.

You can start with one issue and the tools you already use. When several changes have to add up to something a human
cares about, give that outcome a name, a human owner and a demonstration. We call that a batch.

## Start here

- **[Give us a harder job](explanation/philosophy.md)** if you're wondering where the human fits when agents can write
  the code.
- **[Get the paragraph back](tutorials/your-first-improvement.md)** if you'd rather try it. Bring Python, a terminal and
  your usual agent. You'll see a passing test and a broken app in the same minute.
- **[Two devices, one wedding speech](tutorials/your-first-batch.md)** if you've already had the pleasure of watching
  every task succeed and the project fail. You'll make the acceptance decision yourself, on paper.

## I have work to do

- [Write an issue an agent can finish](how-to/write-an-issue.md)
- [Coordinate a batch without supervising every keystroke](how-to/coordinate-a-batch.md)

## I want to use the tools

Start with [a basic installation](how-to/install-hillclimb.md). There's an optional throwaway project with a local Git
remote. Use it to [make the gate reject a broken result](how-to/define-your-gate.md), then
[land the corrected change](how-to/land-a-change.md) without touching a shared server.

Already installed? [Adapt the templates](how-to/adapt-hillclimb.md) or
[upgrade without losing local changes](how-to/upgrade-hillclimb.md).

## I need to look something up

- [Repository layout and installation ownership](reference/repository.md)
- [Command arguments, effects and failures](reference/commands.md)
- [Configuration defaults and precedence](reference/configuration.md)
- [Document types and lifecycles](reference/documents.md)
- [Template rules and validation limits](reference/templates.md)

## I want to understand the reasoning

| Question                                     | Read                                                    |
| -------------------------------------------- | ------------------------------------------------------- |
| Why isn't a batch just a list of issues?     | [Issues and batches](explanation/issues-and-batches.md) |
| What can I let an agent do without me?       | [Human attention](explanation/human-attention.md)       |
| The gate passed. What do we actually know?   | [Verification](explanation/verification.md)             |
| What should survive a closed conversation?   | [Project knowledge](explanation/project-knowledge.md)   |
| How do we stop missing the same thing twice? | [Improving the loop](explanation/improving-the-loop.md) |
| When does all this become a waste of time?   | [Failure modes](explanation/failure-modes.md)           |

## See it in practice

We use Hillclimb to build Hillclimb. Browse [issues](../.hillclimb/board/issues/) and
[batches](../.hillclimb/board/batches/). Here's
[a real batch](../.hillclimb/board/batches/0005-validate-hillclimb-v1.md) with its issues, evidence and an account of
what we still couldn't prove.

You're welcome to use [the scripts and templates](../hillclimb/). We
[expect you to change them](../.hillclimb/decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md).
