# Write an issue an agent can finish

Use this when you've spotted a problem and want someone else to take it from here. Give them enough context to **tell a
good result from a plausible one** without having to reconstruct your conversation.

## Show the gap

Try the thing that's bothering you on the current version. Keep the smallest example that still hurts. Include the
input, the conditions and what actually happened. If you have only a suspicion, label it as such.

Compare these two requests:

> Implement autosave using IndexedDB. Add a `StorageManager` with save, load and delete methods. Debounce saves by 500
> ms.

An agent could do all of that, close the editor after 400 ms and lose your last word.

Here's what we'd hand over instead:

> **Keep the last word when I close a draft offline**
>
> **Problem:** In the web editor, disconnect and open an existing note. Add a final word and immediately close the tab.
> Reopen the note offline in the same browser profile. The rest of the text survives, but the new word is gone. Waiting
> a second before closing seems to help.
>
> **Goal:** I can finish a sentence and close the tab without hovering over it like a nervous parent.
>
> **Acceptance criteria:** The reopened note contains the exact edited text, including the last word and punctuation.
> Existing drafts still open.
>
> **Verification:** Start with “Meet me at the” and append “ station.” including the space. Close immediately, reopen
> offline and compare the entire sentence. Repeat with a different ending. Check an untouched draft too.
>
> **References:** Attach the screen recording and browser version here.

Supply the actual recording or a link to a reproducible case. A reference to something in your head is particularly
difficult to click.

## Say what really constrains the solution

If the editor runs inside a kiosk with a fixed browser version, name it. If a previous storage experiment lost data,
link the finding. If you happen to like IndexedDB, that's a suggestion. The agent should be able to propose something
better.

## Give the issue a stopping point

Ask somebody else how they'd demonstrate success. If their answer is “show you the new class,” try again. If their
answer involves a second device, conflict resolution and account recovery, ask which parts can be verified
independently. Keep the combined outcome in a [batch](coordinate-a-batch.md).

Before handing over, make the limits of delegation explicit. For example: “You can land a local fix after verification.
If this requires changing the on-disk format, bring me the options first.”

When the gap closes, record the result and how somebody can check it again. If your project uses
[our issue template](../../hillclimb/templates/issue.yaml), that's the resolution. A link to a reproducible test is
worth considerably more than “fixed.”
