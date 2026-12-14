# What should survive the conversation?

Close every conversation you've had with an agent this week. Give a new contributor the repository. How long before they
try the very clever idea you spent Thursday ruling out?

There's a reason to write something down.

We assume the next contributor can read the code. These days they can also ask an agent to trace a call through twelve
modules while they make coffee. A paragraph explaining that `saveNote` saves a note has some fairly stiff competition.

## What can't they recover cheaply?

Imagine we tried to store pending edits in a browser cache. It worked beautifully until the operating system reclaimed
the space. We abandoned the experiment. The current implementation contains no trace of it.

Three different things might deserve to survive:

- **Research:** which devices we tried, how we provoked eviction, what disappeared and where the experiment was
  inconclusive. Include enough detail to repeat it.
- **A decision:** we agreed never to keep the only copy of an unsent edit in evictable storage. Who made that call? What
  did it cost us? What alternatives did we consider?
- **Architecture:** where unsent edits live today and which parts of the application can remove them. Give a newcomer a
  route through the system, especially across boundaries that are hard to see from one file.

Writing three documents for every experiment would be a fine way to cure us of experimenting. Keep the pieces that
somebody's going to need.

## Some knowledge ages backwards

An architectural description of a storage engine we removed last year is actively unhelpful. Fix it with the change or
delete it. Keep research useful too: retire obsolete instructions, distinguish observations from guesses and keep
negative results that still save work.

An old decision gets particularly interesting the day we disagree with it. What did those people know that we don't?
Occasionally those people are us, six months ago. Keep their reasoning intact. If we reverse the decision, record why
and link the two records both ways.

The same distinction applies to work. A resolved **issue** tells us what was wrong and how we checked the fix. An
accepted **batch** preserves the combined result and what we learned. To find out who needs help _today_, read
[the board](../../.hillclimb/board/BOARD.md) instead of excavating old batches.

## Start small

Our [project brief](../../.hillclimb/research/PROJECT.md) tells a newcomer what we're trying to do and where Hillclimb
stops. It's the only document our shipped templates require in an otherwise empty installation. Add an architecture map
when there's somewhere to get lost.

And if you're wondering why we haven't added seventeen settings for customizing the board,
[we wrote that down](../../.hillclimb/decisions/0001-keep-hillclimb-a-methodology-with-an-adaptable-reference-implementation.md).
You could spend all day reading the board generator and never find out.
