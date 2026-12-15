---
name: install-hillclimb
description: >-
  Install or upgrade Hillclimb while preserving the project's own checks, templates and knowledge.
  Use this skill only when the user asks to install or upgrade Hillclimb.
---

# Install or upgrade Hillclimb

Inspect the project's instructions, Git state, existing checks and `.hillclimb/` before writing. Respect local policy on
commits and pushes. If the installation is partial or its origin unclear, investigate rather than copying over it.

Check for Git and uv. Use a separate checkout of [Hillclimb](https://github.com/A-Box-of-Scraps/hillclimb) or the
project's recorded upstream. Resolve the requested revision (default: upstream HEAD) to a full commit ID. Review the
code before running it.

## Install

1. Only for a fresh installation, copy the committed contents of `hillclimb/`, including hidden files, into the
   project's `.hillclimb/`. Include the root license. Never copy upstream's `.hillclimb/`.
2. From the repository root, run `uv sync --project .hillclimb --locked`, then `uv run --project .hillclimb --locked
   .hillclimb/scripts/new.py project "<project name>"`. Draft `.hillclimb/research/PROJECT.md` from what you learned.
   Grill the user about gaps in purpose, boundaries and what counts as an improvement. Don't invent commitments or a
   backlog.
3. Adapt `.hillclimb/scripts/gate.py` to run the project's own checks alongside document validation. If nothing checks
   the actual result, agree on a useful first check with the user.
4. Offer to add this to the project's `AGENTS.md`, preserving existing instructions:

   > We use Hillclimb. Project knowledge and work records live in `.hillclimb/`. Use the `use-hillclimb` skill when
   > working on this project.

[Installation guide](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/docs/how-to/install-hillclimb.md)

## Upgrade

Read `.hillclimb/metadata.yaml`. Compare the recorded upstream distribution with both the local installation and the new
distribution. Recover a missing baseline from history or ask before proceeding.

Apply the upstream differences, not a fresh copy. Preserve local policy, templates, settings and authored documents.
Flag overlapping edits, including removals. Resolve intent with the user before replacing their work.

For scripts with inline metadata, migrate extra dependencies to `.hillclimb/pyproject.toml` and remove the inline
blocks. Use `sys.executable` for gate-to-validation calls. Update custom Hillclimb commands to use `uv run --project
.hillclimb --locked`, not the host project. Keep the host's test commands. Run `uv sync --project .hillclimb --locked`.

[Upgrade guide](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/docs/how-to/upgrade-hillclimb.md)

## Verify either path

Run `uv run --project .hillclimb --locked .hillclimb/scripts/validate.py` and `uv run --project .hillclimb --locked
.hillclimb/scripts/gate.py` against the intended baseline. For a local smoke test use `gate.py --target HEAD`. In a
disposable copy, prove a known defect fails and the correction passes. Check custom behavior independently of
validation.

After verification, record the upstream `repository` and full `revision` in `.hillclimb/metadata.yaml`. Report what
changed, what you verified and anything unresolved.
