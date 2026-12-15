# Commands

Run these from the root of a project with an [installed snapshot](../how-to/install-hillclimb.md). Each accepts
`--help`. Run `uv sync --project .hillclimb --locked` to prepare the shared Python environment. The `--project` option
selects Hillclimb without changing the working directory. `--locked` rejects a stale lockfile. The last two commands
require Git and a commit. All five return zero on success and nonzero on failure.

The installation is located from the script path. Relative file arguments to `validate.py` are resolved from your
current directory.

## new.py

```text
uv run --project .hillclimb --locked .hillclimb/scripts/new.py TEMPLATE [TITLE] [--directory SUBDIR] [--filename NAME.md]
```

Creates a UTF-8 Markdown skeleton without overwriting an existing file. Use the template filename without `.yaml`. Quote
a multiword title. A collection needs a title. A fixed path uses the template name when the title is omitted.

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/new.py issue "Recover an offline draft"
uv run --project .hillclimb --locked .hillclimb/scripts/new.py research "Cache eviction" --directory storage
```

A recursive collection accepts subdirectories relative to its root. A filename override is a single filename and must
still satisfy the naming rules. Neither option applies to a fixed path. The skeleton reflects defaults and currently
required fields. Fill in the blanks before validation. New conditional requirements can appear when you change a status.

## board.py

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/board.py
```

Reads the templates and batch records, checks them and writes `.hillclimb/board/BOARD.md` only if its bytes need to
change. Requires a batch template. Invalid batches stop generation before replacing the previous board. Refuses a
symbolic link at the output file.

The shipped renderer lists open and blocked batches by numeric ID. Unassigned work appears under **Available**. Assigned
work is grouped by responsible human, sorted by name ignoring case. Blocked work is marked in either group. Standalone
issues never appear.

## validate.py

```text
uv run --project .hillclimb --locked .hillclimb/scripts/validate.py [PATH ...]
```

No arguments: check all templates, required documents, collection membership, filenames, fields, local links, reciprocal
decision links and board freshness. A project with no active batches can omit the board. An existing board must be
current, even when empty. Validation never regenerates it.

With paths: check selected documents, still loading the templates and discovering the collections. Include the board
path to check its contributing batches and freshness. A targeted check doesn't establish that the whole project is
valid. An existing file outside the template patterns is not a document check. Look at the reported document count.

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/validate.py .hillclimb/research/PROJECT.md
```

## gate.py

```text
uv run --project .hillclimb --locked .hillclimb/scripts/gate.py [--target BRANCH_OR_REVISION]
```

Builds Git context and executes [project-owned Python checks](../how-to/define-your-gate.md) from the current checkout.
Context resolution doesn't fetch. The default [target](configuration.md#git) needs a local remote-tracking ref. For an
explicit short name, try the selected remote's tracking branch, a local branch, then a revision. Explicit `HEAD` checks
against the current commit. It does **not** locate a remote baseline.

The context includes differences from the target commit plus staged, unstaged and untracked changes. A detached checkout
is reported as `HEAD`. Dirty work is allowed and identified. Changes under watched paths are shown for review, not
rejected automatically. The shipped policy checks documents. Any recorded failure makes the command fail. Custom checks
can have side effects.

## land.py

```text
uv run --project .hillclimb --locked .hillclimb/scripts/land.py [--target BRANCH] [--dry-run]
```

Requires a clean tree, no unfinished Git operation and an existing branch on the
[selected remote](configuration.md#git). A target override is a short branch name. Use a separate working branch: the
command refuses to rebase the local target branch itself.

**Dry run:** queries the remote tip without updating refs, fetching objects, rebasing, running the gate or pushing. If
the tip isn't available locally, ancestry can be unknown even on a successful dry run.

**Real landing:**

1. Acquire a lock shared by local worktrees for this remote and target. Fetch its tip into the remote-tracking ref.
2. If the candidate is already included, finish successfully without another gate or push. Otherwise rebase divergent
   work onto the fetched baseline. Conflicts require human resolution. Changed Git settings after a rebase stop the
   command.
3. Run the installed gate with the target branch. Check that the source, commit and clean state still hold. Require
   fast-forward ancestry and push the verified commit only if the remote still points at the expected baseline.
4. On a confirmed competing advance, release the lock, wait according to the [retry schedule](configuration.md#landing)
   and start again. A new candidate must pass a fresh gate. Rejection, deletion, a failed gate or an exhausted schedule
   stops integration.

A successful push advances the remote branch. It doesn't switch to, or update, a separate local target branch. A failed
invocation can leave fetched refs or rebased commits behind.
[Recovery and remote verification](../how-to/land-a-change.md#when-it-doesnt-go-to-plan).
