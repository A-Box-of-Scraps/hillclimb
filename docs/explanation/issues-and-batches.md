# Why we have both issues and batches

If you want us to spend an afternoon doing something exquisitely pointless, give us a list of forty tickets and ask us
how far along we are. We'll count them.

Here's a better question. Can you finish the wedding speech on your phone after leaving your laptop at home?

## An issue gives an agent a way to finish

An **issue** describes one gap we can check independently. For instance, an edit disappears if we close the editor
before the phone reconnects. We can make that happen, try a change and repeat the experiment.

An agent with permission to handle small, low-risk changes can take that one all the way through integration. Nobody
needs to spend the afternoon moving a rectangle across a screen.

Sometimes an issue starts out as a perfectly reasonable sentence like “I want my notes on both devices.” We investigate.
It turns out we can lose text in three quite different ways. Now we have several issues, each with a useful check of its
own.

## A batch gives those issues a direction

A **batch** is the outcome a human takes responsibility for. We'd like to start the speech on the laptop, work on the
train with the phone offline and read the finished thing on either device. We'll demonstrate that journey before we call
the batch a success.

| Issue                        | What we can already establish                                         |
| ---------------------------- | --------------------------------------------------------------------- |
| Keep edits through a restart | The last sentence is still on the phone tomorrow.                     |
| Deliver a pending edit       | When the phone reconnects, the laptop gets the sentence.              |
| Protect concurrent edits     | If we also changed the laptop copy, neither edit silently disappears. |

These are useful intermediate states. We can integrate each one as long as it preserves what we already value. But even
a perfect score on this list says remarkably little about what it's like to find the right speech in a notebook full of
conflict copies.

That's why the issue list belongs to the batch and not the other way around. Discover a new gap? Add it. Find out two
apparent problems have the same cause? Change the plan. Giving up on offline editing would change the promise we made,
so take that one back to the human.

## Who's looking after this?

Look at `Responsible` in the [batch](../../.hillclimb/board/batches/). If nobody's named, the batch still needs a human.
Either way, it can be blocked. To find the batches that need attention, search for active statuses:

```sh
rg -n --heading '^- Status: (open|blocked)$' .hillclimb/board/batches
```

Completed batches stay at their original paths so the evidence is still there when you need it.

It takes no particular number of issues or agents to justify a batch. One irreversible change to how we store somebody's
life's work might warrant plenty of human attention. A hundred typo fixes might warrant a spell checker.

[Try accepting or rejecting a batch](../tutorials/your-first-batch.md) ·
[Coordinate one in your project](../how-to/coordinate-a-batch.md)
