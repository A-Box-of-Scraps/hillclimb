# Upgrade without replacing your project

An installation is a copy you own. If you've edited your gate, copying a fresh distribution over it is an excellent way
to make every test pass by getting rid of the tests.

Use three versions: **what you installed**, **what you have now** and **what you want to install**. The first one is how
you tell who changed what.

## Establish the baseline

Start at the root of your project with a clean worktree. Commit any local adaptations you want to keep. Work on a new
branch. You'll need a full checkout of the upstream repository outside your project.

```sh
git status --short
git switch -c upgrade-hillclimb
source_repo=../hillclimb-source
cat .hillclimb/metadata.yaml
```

Find the recorded `revision`. If you don't have one, recover the original snapshot from your installation commit and
upstream history first. Don't assume today's upstream version is the one you started with.

Fetch upstream in that separate checkout. The example uses its `origin/main`; substitute a reviewed commit if you want
to pin a different version. The `sed` command below expects the simple, unquoted two-line record in the
[installation guide](install-hillclimb.md). Check both IDs before continuing.

```sh
git -C "$source_repo" fetch origin
old=$(sed -n 's/^revision: //p' .hillclimb/metadata.yaml)
new=$(git -C "$source_repo" rev-parse origin/main)
printf 'Installed: %s\nCandidate: %s\n' "$old" "$new"
git -C "$source_repo" log -1 --oneline "$old"
git -C "$source_repo" log -1 --oneline "$new"
```

## Separate their edits from yours

Use the same shell for the remaining commands. Export the old distribution outside the worktree and compare it with your
installation. `diff` returns 1 for differences. That's what we're looking for.

```sh
scratch=$(mktemp -d)
git -C "$source_repo" archive "$old:hillclimb" | tar -xf - -C "$scratch"
diff -qr -x .venv -x __pycache__ "$scratch" .hillclimb
git -C "$source_repo" diff --name-status "$old" "$new" -- hillclimb/ LICENSE
```

The first comparison will also list your board, research, configuration and other project files. Leave them alone.
Compare paths **relative to the two installation roots**: `$scratch/scripts/land.py` and `hillclimb/scripts/land.py`
refer to the same file. Look for paths that occur on **both** lists, including deletions, renames and new upstream files
that would collide with local ones.

Say you changed `scripts/gate.py` and upstream changed only `scripts/checks.py`. The two edits don't overlap, although
you should still try your gate against the new helper. If both sides changed `gate.py`, inspect all three versions. Keep
your checks, bring over the upstream changes you need and test the combination. Don't let a clean textual merge make the
policy decision for you.

## Apply only the upstream changes

If upstream didn't change `hillclimb/`, skip the patch steps. If both sides changed a file, skip the bulk apply and
review the overlap manually. Otherwise, check the patch before writing anything:

```sh
git -C "$source_repo" diff --binary --no-renames "$old" "$new" -- hillclimb/ > "$scratch/upgrade.patch"
git apply --stat "$scratch/upgrade.patch"
git apply --check -p2 --directory=.hillclimb "$scratch/upgrade.patch"
```

The patch paths start with `a/hillclimb/` or `b/hillclimb/`. Stripping two components and adding `.hillclimb/` directs
them to the installation. If the check fails, stop and investigate. Inspect the patch itself before running the next
command. The new scripts will run with your permissions.

```sh
git apply -p2 --directory=.hillclimb "$scratch/upgrade.patch"
git status --short
git diff -- .hillclimb
```

For overlaps, skip the bulk apply. Compare the old file in `$scratch`, the installed file and the candidate (for
example, `git -C "$source_repo" show "$new:hillclimb/scripts/gate.py"`). Apply the reviewed changes individually,
including additions and removals. Check for changes to the upstream license separately. For example, our pinned snapshot
at `37e42a5` predates the root `LICENSE`. A project upgrading from that revision won't get the license from the
distribution patch. Copy it from the candidate revision as in the
[installation instructions](install-hillclimb.md#copy-one-snapshot).

<!-- remove-after: v0.2.0 -->

## Migrate scripts with inline dependencies

Bring over the distribution's `pyproject.toml`, `uv.lock` and ignore rules together. Keep your local checks in
`scripts/gate.py`. Remove the old `# /// script` block, including its closing marker, or uv will run the script in a
separate environment. Move any extra dependencies imported by your gate into the installed project with `uv add
--project .hillclimb PACKAGE` and review the resulting lockfile changes.

Update shell commands, CI and agent instructions to put `--project .hillclimb --locked` after `uv run` for Hillclimb
scripts only. In a customized gate, add `import sys` and run validation with the gate's interpreter:

```python
gate.check("Hillclimb documents", [sys.executable, ".hillclimb/scripts/validate.py"])
```

Leave commands for your own tests alone. They run from your repository root with your tools.

## Prove the project still behaves like yours

```sh
uv sync --project .hillclimb --locked
uv run --project .hillclimb --locked .hillclimb/scripts/validate.py
uv run --project .hillclimb --locked .hillclimb/scripts/gate.py --target HEAD
```

Use the real target too if you have target-specific checks. Try a deliberate failure in a disposable copy. In our
[speech example](define-your-gate.md), remove the toast from the print edition. The gate must still reject it. Restore
the file. If you customized the board, [check an active batch by name](adapt-hillclimb.md). Inspect the diff for
unexpected changes to authored documents.

Only after those checks, edit `.hillclimb/metadata.yaml` to record the full `new` revision. Review the staged diff,
including new files, before committing:

```sh
git add .hillclimb
git diff --cached --stat
git diff --cached
git commit -m "Upgrade the Hillclimb snapshot"
```

Keep the old snapshot until you're happy with the result. The next comparison starts from the new upstream revision, not
from your customized tree.
