# Make the gate care about your project

Pick a failure you'd be embarrassed to ship. Make it happen on purpose. Your gate should object.

Edit **`.hillclimb/scripts/gate.py` in your project**. It's ordinary Python. Keep the imports and the call to `run`. The
[shipped gate](../../hillclimb/scripts/gate.py) already validates the documents. Add your own checks inside `verify`.

## Start with a known failure

In the [throwaway notes project](install-hillclimb.md#pick-a-project), we publish a plain-text copy of the wedding
speech. The printer gets the export. We want every word we rehearsed, including the toast.

Create these two files at the root of the throwaway project only:

```sh
printf 'Dear friends,\n\nTo Zoë and Sam!\n' > speech.txt
printf 'Dear friends,\n' > print.txt
uv run --project .hillclimb --locked .hillclimb/scripts/gate.py --target HEAD
```

The default gate passes. So far the bride and groom are getting a fairly short speech.

Replace the `verify` function with this one:

```python
def verify(gate: Gate) -> None:
	gate.check("Hillclimb documents", [sys.executable, ".hillclimb/scripts/validate.py"])

	draft = gate.context.repository / "speech.txt"
	export = gate.context.repository / "print.txt"
	if gate.require("Both files exist", draft.is_file() and export.is_file()):
		gate.require("Complete speech", export.read_bytes() == draft.read_bytes(), "print.txt differs from speech.txt")
```

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/gate.py --target HEAD
```

Expect `PASS Hillclimb documents`, `FAIL Complete speech` and a nonzero exit. If you're following the
[landing exercise](land-a-change.md), **leave the toast missing**. We'll try to push this candidate and check the remote
before fixing it.

For a gate-only trial, copy `speech.txt` to `print.txt` and rerun. Expect three passes. This policy checks a delivered
file, not the software that produced it. To test an exporter, run the real exporter in a temporary directory and compare
its output with an independent fixture.

## Fit the policy to your project

- **Run a command** with `gate.check("Tests", ["npm", "test"])`. It runs from the repository root, streams output and
  records failure on a nonzero exit or an inability to start. Arguments are a list, not a shell command.
- **Test a condition** with `gate.require(name, condition, detail)`. The detail is optional. Both methods return a
  boolean. Use it to skip dependent work. Let independent checks run so you get all the useful failures in one trip.
- **Inspect the candidate** through `gate.context`. You get the repository path, source and target names, remote,
  candidate and target commit IDs, changed files and dirty state. For instance, a release target might warrant an
  expensive simulation.
- **Call attention to changes in the measuring stick.** Pass project-relative files or directories to `run(verify,
  review_paths=("tests", "package.json"))`. Scripts, templates, Hillclimb config, project metadata and the lockfile are
  already watched. The notice invites inspection. It doesn't block a push.

Keep checks runnable on demand and leave the checkout clean. Landing runs this gate again on the candidate it intends to
push. A check that rewrites a tracked fixture can pass and still prevent the landing.

Review changes to the gate itself before running an unfamiliar candidate. You're executing code from that checkout with
your permissions. A project-owned gate is useful precisely because you can change it. So can the contributor whose work
it's checking.

[What did that check actually prove?](../explanation/verification.md) ·
[Gate and landing commands](../reference/commands.md)
