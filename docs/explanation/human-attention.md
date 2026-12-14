# What deserves a second pair of eyes?

We'd like to know when our notes app starts sending the contents of a private notebook to a third party. We'd prefer to
find out a little earlier than the third party.

Here's the entire change, in English: include the note body in the crash report.

One line, perhaps. How much review does it deserve?

## Count the people who could get hurt

The size of a diff is a dreadful way to estimate the consequences of getting it wrong. We'd be much happier delegating a
mechanical rename across four hundred files than a change to that one line.

When deciding what an agent can take care of on its own, we ask:

- If this goes wrong, who will notice first? Us, a check, or a customer?
- Can we undo the damage, or can we merely revert the commit that caused it?
- Has a human already made the decision this change implements?

We can revert the crash reporter. We'd have a harder time unreading a few thousand diaries.

A passing gate tells us which checks passed. It doesn't grant permission to make a new decision about somebody's
privacy. An agent should bring that choice to a human, with enough evidence to make it.

## Ask for a demonstration, then interrupt it

For a batch about recovering unsent edits, we'd ask the agent to start with a real note and show us the failure on the
old version. Then repeat the same sequence on the candidate.

Halfway through the upload, shut the laptop.

If the agent can't tell us what should happen next, we've found a good place to spend the next hour. Read the recovery
test together. Ask what the server promises when it acknowledges a write. Follow the path that discards the local copy.
Try the case the agent says can't happen.

Some reviews end after the demonstration. Some turn into a line-by-line examination of a very small part of the system.
We want the freedom to go that deep where it matters. Ceremonially scrolling through everything else eats into the same
afternoon.

## Somebody has to care

Perhaps the speech is perfectly safe, but recovering it involves choosing between two unlabeled timestamps in UTC. We
can imagine the bride's father at the lectern working out whether daylight saving time applies.

We'd send that back.

Having an opinion about what the experience should be is part of the work. The agent can help us explore alternatives.
The human responsible for the [batch](issues-and-batches.md) owns the decision to accept one, and the consequences of
being wrong.
