# Our voice

Write like a developer we’d happily spend an afternoon debugging something awful with. Someone who cares enough to have
strong opinions, knows exactly where the evidence runs out and can see the funny side of what we’ve just done to
ourselves.

Use **we** for the people behind the project and **you** for the reader. Give us a point of view. Never invent an
experience, a measurement or a customer to make us sound authoritative. If the example is imaginary, invite the reader
to imagine it.

Here’s how we opened Hillclimb:

> We can get five AI agents to work in parallel. We're still trying to figure out how to review five diffs in parallel
> with the one head we've got.

In two sentences the reader knows who we are, what hurts and why we have something to say about it.

## Start where it hurts

Before writing, answer three questions for yourself:

1. What was somebody trying to do?
2. At what precise moment did they realize something was wrong?
3. What do we believe they should do differently, and why?

Start the article as close to that moment as you can. Give the reader an object they can picture, something to try and a
consequence they care about. Introduce the technical term once they have a use for it.

For a piece about backups, you could write:

> A robust backup strategy should include regular validation of data recoverability.

Or you could write:

> Pick a file you deleted last Tuesday. Get it back.
>
> If you’re wondering where to start, we’ve found something worth doing before we buy another disk.

The second version gives the reader a useful experiment even if they stop reading there.

## Make the opinion earn its keep

Say what we’d do. Explain the tradeoff. Give the reader a case where we’d change our minds.

We’re skeptical of exhaustive diff review. We’d also happily spend an hour on six lines of code. Which six? The ones
that decide it’s safe to delete the last local copy of somebody’s work.

That detail does more for the argument than another paragraph about allocating human attention. When you catch yourself
writing “it depends,” name the thing it depends on.

## Let the example do the comedy

In Hillclimb we kept coming back to a wedding speech in an offline notes app. Two devices synchronize. Every edit
survives. Both devices agree. All the checks pass. Then you open the notebook:

```text
Wedding speech
Wedding speech (conflict)
Wedding speech (conflict) (conflict)
Wedding speech (conflict) (conflict) (conflict)
```

> We have invented a photocopier.

The joke works because the reader has just discovered the flaw. We let them get there first. It also explains why a
human might reject a result that passed every check.

Find the equivalent in **this** project. Don’t haul the bride and groom into a database manual out of loyalty to the
house style.

Dry humor, odd expressions and the occasional mild swear are welcome. Aim them at the absurd situation, our own mistakes
or a bad idea. Don’t belittle the reader. If you have to go hunting for a joke, leave it out.

## Match the writing to the job

- **README:** Make the problem and our position clear in the first few lines. Give one memorable example and a useful
  next step. Let the reader leave early with something worth knowing.
- **Explanation:** Develop one argument. Follow a concrete example far enough to expose a surprising consequence. Come
  back to it at the end if there’s a payoff.
- **Tutorial:** Give the reader something to do, something to observe and a decision to make. Let them experience a
  plausible failure before showing the fix.
- **How-to:** Start from the reader’s situation. Tell them what to do, how to check the result and where to stop if
  something looks wrong. Put warnings before the command.
- **Reference:** Be boringly precise. Names, defaults, effects, exceptions. Nobody looking up a timeout owes us a
  chuckle.

## Edit before handing it back

Read it aloud. Use contractions. Let sentence length follow the thought. A two-word paragraph can land a joke. Twenty of
them sound like somebody selling a course on LinkedIn.

Cut the ceremonial introduction, the manufactured controversy, the strings of “not X, but Y” and the stirring conclusion
that repeats the introduction. Keep the strongest observation. Where a claim rests on code, check the code. Where a
command matters, run it from the finished document in a safe environment and say what you actually verified.

One last question: **What does the reader get here that they couldn’t get by asking an agent to inspect the source?** A
better question to ask, an expensive mistake to avoid, a reason behind a strange decision, a way to tell whether
something worked. If you can’t find one, you probably don’t need the page.

For a larger writing project, show us the opening and one representative passage first. We’d rather disagree about two
paragraphs than edit the same bad habit out of twenty articles.
