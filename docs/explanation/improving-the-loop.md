# Improve the way we improve things

The first time we installed Hillclimb in a fresh project, running our own Python scripts could leave the checkout dirty.
Python had created bytecode caches. Our development repository ignored them. The new project didn't.

This was particularly endearing in a tool that refuses to land changes from a dirty checkout.

We could fix the immediate problem by ignoring the scripts' cache in the distribution. But why had we needed another
repository to find it?

Because we'd been testing an installed tool in a project that already knew how to live with it.

## Two things changed

We [recorded the failure](../../.hillclimb/board/batches/0004-land-verified-candidates.md#retrospective) and took a
second job into the next batch: try to use Hillclimb as a stranger would. Today [a test](../../tests/test_consumer.py)
copies the distribution into a disposable project, gives it a policy of its own and tries to deliver a result. It checks
the state of a fresh clone afterwards.

We got a better installation. We also got a way to find the next installation problem without waiting for a stranger to
be kind enough to report it.

## What a retrospective is for

At the end of a batch, we'd like to remember the moment somebody said “hang on.” What did we believe just before that?
What finally showed us otherwise? Could we have found out sooner?

Sometimes the useful change is a test. Sometimes it's a shorter route to a demonstration, a better example in an issue,
or deleting a ritual that hasn't caught anything since the last person who understood it left.

Try the proposed improvement on the incident that prompted it. If the new test would have passed on the broken version,
we've added a little more time to every run and achieved bugger all. If it would have caught the problem but takes all
afternoon, perhaps run it when preparing a release instead.

A retrospective can uncover a substantial piece of work. Give that its own issue or batch. The current one doesn't have
to stay open until we've perfected software development.

## There's a bill for all this

The [next retrospective](../../.hillclimb/board/batches/0005-validate-hillclimb-v1.md#what-remains-unproven) records
something we still hadn't established: whether these mechanics actually saved people review time on other projects.
Passing our own tests didn't answer that question.

That's a useful standard to apply to Hillclimb itself. If a practice costs more attention than it saves, we're
interested in trying life without it.
