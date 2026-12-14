# Give us a harder job

Suppose an agent can now do in an afternoon what used to take us a month. What are we going to do with the rest of the
month?

Well, there's a project we've been putting off because it would take ten years.

That's what interests us about working with AI. We want to attempt things so far beyond our current abilities that we'd
have been embarrassed to suggest them in a planning meeting. If we ever get a hundred times better at this, we'll have
an excellent view of what's another hundred times out of reach.

We do have a small problem. Getting an agent to produce a change is cheap. Finding out whether we should keep it still
costs us attention.

## Start with the thing that hurts

You write a paragraph on the train. You quit your notes app, open it again and the paragraph is gone. You can remember
the first sentence. The second one, the one you spent twenty minutes on, has apparently gone out for a walk.

At this point you have an unusually good description of what you want from the software. Resist the urge to turn it into
a description of a database.

Tell an agent what happened. Give it a way to make the failure happen again. The same text, right down to the last line
break, ought to survive quitting and reopening the app without a network connection.

Perhaps the app already stores every keystroke locally and then helpfully replaces your draft with an empty response
when the server is unreachable. You were about to commission a second storage system.

We want to be fussy about the outcome and leave the person or agent doing the work room to surprise us. If we already
know how every class, method and conditional should work, we have a perfectly good language for expressing that. It's
the one the application is written in.

## Why hill climbing?

In the optimization algorithm, you evaluate where you are, try a move and compare the result. If it's better, that's
where you start the next attempt.

The lovely thing about software is that we can try a particularly stupid move in a separate checkout and throw the whole
thing away before lunch. We can also try three promising moves at once. What we can't do is assume that three changes,
each an improvement over Monday morning, will work together on Monday afternoon.

So we give agents room to explore in parallel and integrate one change at a time. Each candidate has to prove itself
against the latest state of the project, including what the last agent just improved.

**We don't trade away things we still value.** If the paragraph survives a restart but opening an old note now destroys
it, back the change goes. On the other hand, if we've deliberately retired an old file format and converted the last
notebook that used it, we don't need to carry two readers and a migration framework until the heat death of the
universe.

There's a catch. A hill climber can reach a point where every small move looks worse, even though there's a much better
solution somewhere else.

Suppose we keep shaving milliseconds off the time it takes to contact the server. No amount of ingenuity is going to get
us a sufficiently low ping from the middle of a railway tunnel. We need to be able to write without contacting the
server at all.

That's a useful job for a **batch**. It gives several **issues** a destination beyond the next small improvement. One
issue might establish that we can recover a local draft after a crash. Another might make it possible to tell which
version of a note an edit was based on. Each result can be checked independently and integrated without breaking
anything we value. Neither, on its own, gives us a notebook we'd trust on two devices.

## A perfectly good time to say no

Here's a demonstration. Edit a note on your phone and your laptop while both are offline. Reconnect them. Both edits
survive. Both devices agree. All the checks pass.

Now open your notebook.

```text
Wedding speech
Wedding speech (conflict)
Wedding speech (conflict) (conflict)
Wedding speech (conflict) (conflict) (conflict)
```

We have invented a photocopier.

You can reject this. You don't owe the software an apology for failing to anticipate this particular species of nonsense
when you wrote the acceptance criteria. You know something about the problem now that you didn't know then. Keep the
batch open, show the agent what you saw and work out what a useful result would look like.

A **gate** is the set of checks a candidate has to pass before we consider integrating it. It's a good place to remember
that we once lost a paragraph. It's a lousy place to put the entire burden of caring about the experience of writing.

That part is ours.

## Spend attention where it buys something

We don't believe we're going to give the fourteenth generated diff of the afternoon the same thoughtful review we gave
the first. We can certainly scroll to the bottom of it.

For a small fix with limited consequences, we can give an agent permission to investigate, fix, verify and integrate it
on its own. For the synchronization work, we'd like a demonstration. Then we might spend an hour on six lines of code.

Which six? The ones that decide it's safe to delete the last local copy of a note.

Show us the test for an interrupted upload. What does the server's acknowledgement actually guarantee? Kill the app
right there. Now open it again.

That kind of review takes concentration. We'd rather have some left for it. We also want to be able to close every agent
conversation, come back on Monday and find out what's underway, what changed and why we believed it worked. That's what
we ask of [our board](../../.hillclimb/board/BOARD.md) and the records behind it.

We can delegate a great deal of work, but we're still responsible for what we put in people's hands.

## The other thing we're building

When a blank editor gets through a passing gate, we have two interesting questions. Why did the text disappear? And how
did we come to believe it wouldn't?

Perhaps our test wrote to a database and read the row back. It never opened the editor. At the batch retrospective we
can put that test next to the failure and decide whether to add a check that actually restarts the app offline. Now the
next agent can discover the problem in a minute without waiting for us to take another train.

Sometimes getting from “we'll find out on the next train” to “we'll know in a minute” is the most valuable work in the
project. There's a limit to this. We can put a simulation of atmospheric optics in a gate. We can't go outside and wait
for a rainbow every time we want to merge a patch.

Hillclimb works best where we can get useful feedback quickly and reliably. We improve the thing we're building and the
way we find out whether it's any good. The [scripts and templates](../../hillclimb/) are how we happen to do some of
that work. You're welcome to take them apart.

As for the notebook, we'd like to open it on either device and pick up the sentence exactly where we left it.

We have a wedding speech to finish.
