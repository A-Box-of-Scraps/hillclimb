# Coordinate a batch without supervising every keystroke

Use a batch when several changes must work together or when the outcome deserves a human decision. Start with the
problem and the issues you already know about. You can discover more as you go.

## Agree on a demonstration

Write down three things with the responsible human:

1. **Baseline:** what happens today, on which revision, with which input?
2. **Target:** what should somebody be able to do afterwards? What must still work?
3. **Demonstration:** what will we actually try on the combined result, and what would make us say no?

For offline editing we'd keep the original note, edit it differently on two devices and reconnect them in either order.
We'd refuse a result that silently loses an edit. We might also refuse a result that makes recovering the edits a
full-time job.

If nobody can run the demonstration, make establishing a useful trial the first piece of work.

## Make ownership visible

Give the batch a name that describes the outcome. Put it on the board as available until a human takes responsibility.
Once assigned, show their name. If progress depends on something outside the team's control, mark the batch blocked and
record what would unblock it.

Link the [issues](write-an-issue.md) instead of copying their contents. Give each active issue one coordinating batch so
two people don't both think they're steering the same change.

## Let the work move

Give contributors the shared target, constraints, relevant evidence and boundaries of their authority. Let them
investigate independent questions in parallel. When two changes depend on one another, agree on the behavior at the
boundary before either side relies on it.

Follow the project's Git conventions. Otherwise, name each working branch after its document, keeping the number and
dropping `.md`. For example, `hillclimb/batch/0001-offline-editing` can coordinate work from
`hillclimb/issue/0001-recover-offline-drafts`. Issue and batch IDs are independent.

Integrate one verified change at a time against the latest baseline for that target. If the baseline moves, check the
candidate again. An intermediate state can be incomplete. It must still protect the properties we value.

Add, split or drop issues as you learn. Record surprises that affect coordination. Go back to the responsible human
before changing the target or taking on a new risk. “We can simplify this enormously if we stop supporting offline use”
qualifies.

## Ask for a decision

Have the contributor run the agreed scenario on the combined candidate. Compare it with the original failure. Ask what's
still uncertain. Examine particular tests, implementation choices or evidence where the consequences warrant it.

- **No:** record the concrete objection. Keep the batch open, add the missing work and arrange another demonstration. A
  passed gate doesn't get a vote.
- **Yes:** the human records who accepted what, when and on what evidence. Keep the short retrospective: what fooled us,
  what cost attention and what should change next time?
- **No longer worth pursuing:** cancel the batch and preserve the reason. Don't dress it up as a successful delivery.

Refresh the board after status or assignment changes. Completed work should leave the active view, not disappear from
history.

For a real example, compare
[the original landing target](../../.hillclimb/board/batches/0004-land-verified-candidates.md#target) with
[what surprised us](../../.hillclimb/board/batches/0004-land-verified-candidates.md#retrospective). Our
[batch template](../../hillclimb/templates/batch.yaml) is there if you want it.
