# Hillclimb

One verified improvement at a time.

## What is that?

Hillclimb is a methodology for humans and AI agents to work together on projects where results can be checked quickly
and reliably.

Say you're building a new _(and super cool)_ notes app. Before asking an agent to implement offline storage, try
answering this question:

**If I write a draft, quit the app and reopen it offline, is my text still there?**

## How it works

1. **Find a gap.** Try the scenario on the current project. If the draft disappears, write an issue describing what
   failed and how to verify the fix.
2. **Coordinate the work.** If saving and restoring drafts need separate issues, group them into a batch with one shared
   goal. Agents can work in parallel.
3. **Verify the result.** Try the original scenario on the combined changes. If the exact text comes back, keep a check
   that will catch a future regression.

Each verified result becomes the baseline for the next improvement.

**We use Hillclimb to build Hillclimb.**

Browse [our batches](.hillclimb/board/batches/) or explore the [templates and scripts](hillclimb/) we use in this
repository.

## Changelog

All notable changes to this project are documented [HERE](CHANGELOG.md)!

## License

Licensed under the [MIT License](LICENSE) by A Box of Scraps.
