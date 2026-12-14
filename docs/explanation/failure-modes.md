# How to get very good at the wrong thing

It's possible to make every number on a dashboard go up while the product gets worse. We know a particularly effective
way to improve the average time it takes to save a note: return immediately.

Here are a few signs we'd stop and investigate.

## The score gets better. The experience doesn't.

A fast save matters because we want to get on with writing without losing anything. Start the stopwatch at the
keystroke. When do you stop it? When the interface responds? When the text survives a crash? Those are two different
properties. Measure both before congratulating the agent on its speedup.

A model asked to score readability might prefer a paragraph of comments above every line. Try asking a fresh contributor
to find the deletion bug. See [what the check actually proved](verification.md).

## The agents keep finding work

We sent an agent to fix a misspelling in a menu. It's now halfway through internationalizing the date picker.

Who wanted that? What pain would it relieve? An agent can record a discovery without granting itself permission to
pursue it. If we can't explain what gets better, leave it alone. Parallel work makes it particularly easy to spend a
great deal of effort in directions nobody chose.

## We're maintaining two implementations

One is written in Python. The other is an issue with forty-seven numbered steps describing what the Python must do. They
disagree on step twelve.

Keep the outcome, the evidence and any real constraints. If the disk format has to be readable by a deployed device that
can't be upgraded, say so. If we simply used that format once, find out whether anything still depends on it. Protecting
a user's data and preserving every historical accident are different jobs.

## The checks take so long that everyone skips them

Watch somebody make a small change. When do they first learn they've broken something? Move the cheapest useful
observation closer to that moment. Keep the full trial where the consequences warrant it. If a check fails so often that
the standard response is to run it again, investigate the check.

And if convincing evidence takes a six-month field trial, say so. We may be able to iterate on a simulation. The result
remains a claim about the simulation until we've tested the connection to the world.

## Nobody wants the improvement

We've made searching a notebook of ten million entries instantaneous. Our customers have thirty notes apiece and can't
find the one they wrote yesterday because the app sorts by creation date.

Go watch somebody look for a note. **We may need a different hill.**
