# Adapt Hillclimb without losing a batch

Suppose your team calls active work `underway` instead of `open`. Change the template, run the validator, get a green
result. There's just one small matter. Your usual search for active work returns nothing.

Let's reproduce that in a disposable copy of an [installed project](install-hillclimb.md). Use a clean branch. Start
with a project brief and no existing issues or batches so the example paths match.

## Find an active batch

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
uv run --project .hillclimb --locked .hillclimb/scripts/validate.py
rg -n --heading '^- Status: (open|blocked)$' .hillclimb/board/batches
```

Check that the search finds `0001-finish-the-speech.md`. Open the batch and follow the issue link.

## Make the vocabulary change

In `.hillclimb/templates/batch.yaml`, change the `Status` choices and default to:

```yaml
choices: [underway, blocked, accepted, cancelled]
default: underway
```

Keep the surrounding indentation. Update the guidance too. In `.hillclimb/board/batches/0001-finish-the-speech.md`,
change `Status: open` to `Status: underway`. Leave the issue alone: it has its own vocabulary.

Run the same two commands again. Validation passes. The search misses the batch because it still looks for `open`.

## Check the new vocabulary

```sh
rg -n --heading '^- Status: (underway|blocked)$' .hillclimb/board/batches
```

You should see `0001-finish-the-speech.md` again. Mark the batch `blocked` and check that you can still find it. Cancel
it, add a **Resolution** explaining why and validate again. Now the search should come up empty.

Update any saved searches and agent instructions that assume batches start as `open`. Commit those changes with the
template and affected records. When upgrading, keep the same before-and-after check.

[Template rules](../reference/templates.md) · [Keep local changes on upgrade](upgrade-hillclimb.md)
