# What did that check actually prove?

We once tried to publish a list of all the primes below twenty. Our document checks passed. We'd forgotten nineteen.

We'd carefully verified the paperwork.

That failure is deliberate in [our consumer test](../../tests/test_consumer.py). The project-specific gate independently
works out which numbers are prime and rejects the incomplete table. Nothing about validating a beautifully written issue
could have told us that nineteen was missing.

## Give the change a chance to fail

Before we ask for a fix, we want a rough idea of how we'd recognize one. “Quit the editor offline, reopen it and compare
the text” is enough to get started. We don't need to design the storage engine or even write the automated test yet.

Try the check on the broken version. If it already passes, congratulations on saving yourself the trouble of running it
on the new one.

A useful check observes something we value, can be repeated independently of the contributor's account of what happened,
and costs little enough to use as often as we need it. For the editor, keep a copy of the input outside the app. Compare
it with what a fresh process displays. Asking the save function whether it succeeded is a rather intimate conversation
with the suspect.

## What goes in the gate?

A **gate** is the set of checks we require a candidate to pass before integration. It accumulates things we've learned
to protect. A formatter can settle arguments about tabs. A type checker can catch an impossible call. Neither has read
your wedding speech.

We might run fast checks on every edit and ask more of a candidate before integration. Start two copies of the app.
Interrupt an upload. Have another agent examine the recovery code. A slow gate can be worth the wait if we can run it on
demand.

We can ask a model to review code for readability, for example. Give it a specific task: “Find every path that deletes
an unsent draft. Explain the conditions and cite the code.” Check its answer against the paths we know about. Try the
same question on the previous version without telling the reviewer which is newer.

That's more useful to us than watching readability go from 7.4 to 7.6. For a consequential comparison we might repeat it
with models from different labs. Agreement can still reflect a shared blind spot. If the verdict keeps flipping on
identical input, we wouldn't give it the power to block an integration.

## Know where the evidence ends

A simulation can tell us what our code does when an acknowledgement arrives twice. It can't tell us how often a
particular phone loses service in a particular tunnel. If we need a field trial, arrange one. Don't make every future
contributor buy a train ticket to get a green build.

The same applies to human judgment. Automate the checks that earn their keep. Bring the remaining uncertainty to the
[person accepting the result](human-attention.md). If a defect slips through,
[investigate the check as well as the code](improving-the-loop.md).
