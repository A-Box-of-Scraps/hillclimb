# Adapt Hillclimb without losing a batch

Suppose your team calls active work `underway` instead of `open`. Change the template, run the validator, get a green
result. There's just one small matter. Your work has disappeared from the board.

Let's reproduce that in a disposable copy of an [installed project](install-hillclimb.md). Use a clean branch. Start
with a project brief and no existing issues or batches so the example paths match.

## Put something on the board

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/new.py issue "Keep the last word"
uv run --project .hillclimb --locked .hillclimb/scripts/new.py batch "Finish the speech"
```

Fill in the generated files. For this trial, one sentence per section will do. In the issue, describe a final word lost
on closing the editor, require that it survive and give the exact steps to reproduce it. In the batch, describe
finishing the speech offline, the current loss and how you'll verify the result after reopening. Use this link under
**Issues**:

```markdown
- [Keep the last word](../issues/0001-keep-the-last-word.md)
```

Both documents need **References**. You can point to `[Project](../../research/PROJECT.md)`. Leave the default statuses
alone for now.

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/board.py
uv run --project .hillclimb --locked .hillclimb/scripts/validate.py
```

Open `.hillclimb/board/BOARD.md`. Check that **Finish the speech** appears under **Available** and follow the link.
That's the behavior to preserve.

## Make the vocabulary change

In `.hillclimb/templates/batch.yaml`, change the `Status` choices and default to:

```yaml
choices: [underway, blocked, accepted, cancelled]
default: underway
```

Keep the surrounding indentation. Update the guidance too. In `.hillclimb/board/batches/0001-finish-the-speech.md`,
change `Status: open` to `Status: underway`. Leave the issue alone: it has its own vocabulary.

Generate and validate again, **in that order**. Now read the board.

Validation can pass with an empty board. The generator selects `open` and `blocked` batches. The validator uses the same
renderer to check freshness. Both agree that your brand-new status is somebody else's problem.

## Fix the assumption and test the outcome

In your installed `scripts/board.py`, find the filter inside `render_board` and change its set of active statuses from
`{"open", "blocked"}` to `{"underway", "blocked"}`. Regenerate and validate. Now check independently:

```sh
grep -F 'Finish the speech' .hillclimb/board/BOARD.md
```

Try a blocked batch with a `Responsible` human. It should move under **Assigned** and retain the blocked marker. Cancel
it, add a **Resolution** explaining why, regenerate and confirm it leaves the board. In a real project, keep a small
fixture covering those transitions rather than requiring this particular speech to stay on the board forever.

Commit the template, affected documents, renderer and regenerated board together. When upgrading, these are deliberate
local changes. If you ask an agent to make the adaptation, give it the same before-and-after demonstration. “Validation
passes” is precisely how we got into this mess.

[Template rules](../reference/templates.md) · [Keep local changes on upgrade](upgrade-hillclimb.md)
