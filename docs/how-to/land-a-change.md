# Land a change on the right branch

`land.py` takes the commit you're on, verifies it against an existing remote branch and tries to advance that branch. It
can rebase your working branch and **push real commits**. Use it only where you have permission to integrate. A passing
gate cannot accept a batch for a human or waive a project's review policy.

For a real project, start on a separate working branch. Commit your work, check `git status` and confirm the remote and
destination with the person responsible. Skip the rehearsal below if you're already set up.

## Rehearse a rejection

This example uses the [local remote](install-hillclimb.md#pick-a-project) and the
[gate with a missing toast](define-your-gate.md#start-with-a-known-failure). Run it from `notes` on `prepare-speech`.
Create `.hillclimb/config.toml`:

```toml
[git]
remote = "stage"
target = "rehearsal"
```

Record what the audience would get right now:

```sh
git remote -v
git ls-remote --heads stage main rehearsal
git add .hillclimb/config.toml .hillclimb/scripts/gate.py speech.txt print.txt
git commit -m "Prepare the print edition"
git status --short
```

The two remote commit IDs should match. Status should print nothing.

## Inspect without integrating

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/land.py --dry-run
```

Read the **source**, **target** and both commit IDs. In the rehearsal the target must say `stage/rehearsal`. If it
doesn't, stop. A dry run contacts the remote but doesn't fetch, rebase, run the gate or push. “Ready for verification”
is quite compatible with “half the speech is missing.”

For a one-off destination, use a short branch name such as `--target release/v2` on **both** the dry run and the real
invocation. An override lasts one command.

## Try the landing

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/land.py
```

In our rehearsal, expect `FAIL Complete speech` and `not pushing`. Check the remote rather than taking the program's
word for it:

```sh
git ls-remote --heads stage main rehearsal
```

Neither ID should have changed. Restore the toast and amend **only this unpublished rehearsal commit**:

```sh
cp speech.txt print.txt
git add print.txt
git commit --amend --no-edit
uv run --project .hillclimb --locked .hillclimb/scripts/land.py --dry-run
uv run --project .hillclimb --locked .hillclimb/scripts/land.py
```

## Check what arrived

```sh
git rev-parse HEAD
git ls-remote --heads stage main rehearsal
```

The verified commit printed by the gate, your current `HEAD` and the remote `rehearsal` ID should agree. `main` should
still point to the original commit. Use the actual remote and branch names in your project. After a rebase, expect a
different candidate ID from the one you started with.

## When it doesn't go to plan

- **Unknown ancestry in a dry run:** the remote tip isn't available locally. Fetch the intended branch and inspect
  again. Don't guess based on a stale local branch.
- **Somebody landed first:** Hillclimb fetches the latest target, rebases if necessary and runs the gate again before
  pushing a new candidate. Repeated advances can exhaust the [retry schedule](../reference/configuration.md). Inspect
  the new baseline before retrying.
- **Rebase conflict:** run `git status`. Resolve and stage the affected files, then use `git rebase --continue`,
  repeating as needed. Or use `git rebase --abort` to abandon the rebase. Once the tree is clean, inspect again and
  rerun landing. If the rebase changed Git settings, review the destination first.
- **Gate failure:** investigate the candidate now checked out. A successful rebase isn't undone by a failed gate. Fix
  the problem, commit, and verify again.
- **Push rejection or uncertain network result:** inspect the remote tip and the server's message. A protected branch,
  deleted target or permissions problem won't be solved by retrying harder. Follow the repository's integration policy.
  Don't force a push.

[Exact landing behavior](../reference/commands.md#landpy) ·
[Who accepts the result?](coordinate-a-batch.md#ask-for-a-decision)
