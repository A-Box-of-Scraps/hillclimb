# Two devices, one wedding speech

In ten minutes you're going to accept two perfectly good pieces of work, reject the result and decide what would change
your mind.

Use a sheet of paper or an empty text file. You'll play the human responsible for the outcome. We'll supply the agents'
proposals. You don't need a working notes app or any Hillclimb tools.

## 1. Set the table

Draw two columns, **Laptop** and **Phone**. Write the same note in both:

> Wedding speech: We met in 2012.

Pretend both devices are offline. On the laptop, correct the year to **2011**. On the phone, add **“It was raining.”**
Keep the year on the phone as 2012.

Our existing app keeps whichever device reconnects last. Reconnect the phone last. Copy its text into both columns.
What's gone?

The correction. Repeat with the laptop last and it's the weather that disappears. Keep this failure handy. It's the
baseline we'll compare against.

## 2. Open a batch

At the top of the page write:

> **Finish the speech on either device.** After editing offline on both, I can recover both contributions from either
> device, finish one speech and get back to writing. I'll try it in both connection orders.

Put your name next to it. You're taking responsibility for deciding whether the result is good enough, not volunteering
to write a synchronization engine.

Here are two issues you can give to different agents:

- **Deliver offline edits.** With only one device edited, reconnect it and check that the other device receives the
  exact new text. Try each direction.
- **Preserve conflicting edits.** Given two independent edits to the same original, make both texts recoverable on both
  devices. Try both arrival orders.

They can investigate in parallel. Give them the original sentence and the two edits so they're talking about the same
problem.

## 3. Check each result

The first agent reports that a pending edit now reaches the other device even after a restart. To exercise the delivery
rule, reset both columns to the original. Change only the laptop year, then copy that change across. Repeat from scratch
with only the phone's weather report. Check the exact text each time.

Keep that behavior. The second agent now has to preserve it.

The second agent proposes this rule for two independent edits: keep the laptop version as the main note and put the
phone version in a conflict copy on **both** devices. The choice of main note doesn't depend on connection order.

Reset the columns. Apply both edits offline as before. Use the rule to reconnect them. Each column should now read:

```text
Wedding speech              We met in 2011.
Wedding speech (conflict)   We met in 2012. It was raining.
```

Can you recover the correction and the weather on either device? Yes. Swap the connection order. Same answer. Both issue
checks pass.

## 4. Try to finish the speech

On the phone, combine the two contributions in the main note: **“We met in 2011. It was raining.”** Delete the conflict
copy. Reconnect the laptop.

Here's something neither agent was asked to test. The app delivers the new text, but doesn't propagate deletions. The
laptop still has its conflict copy. On the next sync it sends that copy back to the phone as a new note.

Put the old copy back in the phone column.

Would you accept the batch? Go back to the sentence you wrote at the top. Both contributions are recoverable. Can you
finish _one_ speech?

We'd say no. Keep the batch open. Leave the two resolved issues alone and add a third:

> A discarded conflict returns when the other device reconnects. After I choose the final speech, both devices should
> keep just that speech across repeated syncs. Never silently discard a version somebody edited in the meantime.

## 5. Try the revised proposal

The agent now proposes that the app remember **which version** you discarded. A reconnecting device drops that exact
copy. A newer edit to it still comes back for your attention.

Run the original experiment again, including the two offline edits. Finish the speech on the phone, discard the extra
copy and reconnect twice. Cross out the discarded version on the laptop too. Both columns should contain one identical,
corrected speech. Repeat with the devices reversed.

One more test: before reconnecting, add “And we missed the bus” to the laptop's conflict copy. Should it disappear?
Apply the rule. You should get a chance to keep that sentence.

If you're satisfied, record what you actually accepted: the revised behavior in this exercise. We haven't established
that a real sync engine survives a crash halfway through a write. That would require a rather more expensive sheet of
paper.

## 6. Leave something useful behind

Write down the one thing you'd change about the next demonstration. Ours: **sync once more after the user thinks they're
done.** That's when we discovered the bug.

That's a retrospective. Now you have a better check for the next batch, and, with any luck, a speech.

[Coordinate a batch in your project](../how-to/coordinate-a-batch.md) ·
[Why issues and batches are different](../explanation/issues-and-batches.md)
