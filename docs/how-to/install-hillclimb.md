# Install Hillclimb in a Git repository

Copy the contents of [`hillclimb/`](../../hillclimb/) into **your** project's `.hillclimb/`. Mind the dot. Copy our
`.hillclimb/` instead and you'll inherit our opinions, our backlog and an excellent chance of running the wrong test
suite.

You'll need Git, [uv](https://docs.astral.sh/uv/), and a shell with `tar`. Your project can be written in anything.
Hillclimb uses its own Python 3.15 or newer. Only Hillclimb developers need mise.

## Pick a project

Start at the root of a clean Git repository with at least one commit, on a working branch. If it already has a
`.hillclimb/`, [upgrade it](upgrade-hillclimb.md) instead.

**Just trying it?** In an empty directory, make a throwaway project and a local remote. You'll need a Git author name
and email. Nothing in this exercise pushes to a hosting service.

```sh
git init --bare -b main stage.git
git init -b main notes
cd notes
git commit --allow-empty -m "Start the notebook"
git remote add stage ../stage.git
git push stage main main:rehearsal
git switch -c prepare-speech
```

There are now two branches on `stage`. We'll land on `rehearsal` later and check that `main` hasn't moved. Stay in
`notes`.

## Copy one snapshot

Use a clean checkout of Hillclimb outside your project. If you already have one, skip the clone and adjust
`source_repo`. Keep the same shell open for the commands below. Review the revision before running its code.

```sh
git clone https://github.com/A-Box-of-Scraps/hillclimb.git ../hillclimb-source
source_repo=../hillclimb-source
revision=$(git -C "$source_repo" rev-parse HEAD)
echo "$revision"
```

The following copies only committed distribution files, including the hidden files that keep the environment and Python
caches out of Git. Stop if a command fails.

```sh
mkdir .hillclimb &&
  git -C "$source_repo" archive "$revision:hillclimb" | tar -xf - -C .hillclimb
```

Keep the license and a record of what you copied. The revision is the **upstream** commit, not a commit in your project.

```sh
git -C "$source_repo" show "$revision:LICENSE" > .hillclimb/LICENSE
printf 'repository: https://github.com/A-Box-of-Scraps/hillclimb\nrevision: %s\n' "$revision" > .hillclimb/metadata.yaml
```

## Prepare the scripts

If your repository is a uv workspace, check that its member patterns don't include `.hillclimb/`. Hillclimb is a
separate workspace, not a package in yours.

From the repository root, create the environment from the shipped lockfile:

```sh
uv sync --project .hillclimb --locked
```

Allow for Python and package downloads on the first run. Commit `.hillclimb/pyproject.toml` and `.hillclimb/uv.lock`,
not the ignored `.hillclimb/.venv/`. You don't need to activate it. If you edit the scripts, select that environment and
use `.hillclimb/` as the BasedPyright project. Leave your project's Python and Ruff targets alone.

## Say what you're building

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/new.py project "Notes"
```

Replace `Notes` in the command with your project name. Open `.hillclimb/research/PROJECT.md` and fill in **Purpose** and
**Boundaries**. Here's the entire brief for the throwaway project:

```markdown
# Notes

## Purpose

Let a nervous speaker print exactly what they rehearsed.

## Boundaries

Plain text in, plain text out. Public speaking lessons sold separately.
```

```sh
uv run --project .hillclimb --locked .hillclimb/scripts/validate.py
uv run --project .hillclimb --locked .hillclimb/scripts/gate.py --target HEAD
git add .hillclimb
git diff --cached --stat
git commit -m "Install Hillclimb and describe the project"
```

On a fresh installation expect six templates, one document and zero validation errors. Using `HEAD` lets you try the
gate without a recorded remote default. The gate reports the uncommitted installation. Review the staged files before
committing.

You've verified that the paperwork is in order. You could delete the entire notes app and this particular gate would
still be delighted.

[Teach the gate something about your project](define-your-gate.md), then [land a change](land-a-change.md).
