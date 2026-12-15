---
name: use-hillclimb
description: >-
  Investigate, coordinate and verify improvements with Hillclimb.
  Use this skill when working on a project that uses Hillclimb.
---

# Work with Hillclimb

Read project instructions and the brief (usually `.hillclimb/research/PROJECT.md`). Consult the board when choosing or
coordinating work. Load other records as needed. Follow local conventions over upstream examples. If the scripts aren't
installed, use the project's tools without installing anything.

## Establish the gap

Reproduce the problem. Record the baseline, desired outcome, how to verify it and what must not regress. Leave room for
better implementations. If you can't tell whether a change helps, improve the feedback first.

Challenge premature solutions and weak checks. Grill the user when goals, constraints or consequences are unclear.

## Scope the work

- **Issue:** one independently verifiable gap. Resolve low-risk issues within delegated authority. File worthwhile
  unrelated findings separately without expanding scope.
- **Batch:** group issues under a human responsible for the combined outcome. Agree on a demonstration. Adapt the issue
  list as you learn. Ask before changing the target or taking on consequential risk.

Refresh the board after status or assignment changes. For older snapshots, follow the project's own commands. If
`.hillclimb/pyproject.toml` exists, run `uv sync --project .hillclimb --locked` from the repository root and use `uv run
--project .hillclimb --locked .hillclimb/scripts/<script>.py`:

- `new.py <template> "<title>"` creates a record. Fill it using the local template.
- `board.py` regenerates the board. Check that the right work appears.
- `validate.py` checks the documents.

## Verify and integrate

Isolate parallel work in separate worktrees. By default, use the numbered document stem for branches:

- `hillclimb/issue/0001-recover-offline-drafts`
- `hillclimb/batch/0001-offline-editing`

Repeat the original check, run the project gate (`gate.py`) and record evidence with the resolution. Keep useful
regression checks.

Follow user and project policy for commits, pushes and integration. Passing verification doesn't grant permission.
Integrate one change at a time per target. Reverify if the baseline moves. Before an authorized `land.py` invocation,
confirm the remote and branch with `--dry-run`. Use the same target for the actual rebase and push.

## Hand back the result

Show what changed, how to reproduce it, remaining uncertainty and decisions worth inspecting. Preserve useful findings
outside the conversation. Update stale architecture and propose records for consequential human decisions.

Demonstrate the combined batch outcome against the baseline. Ask the human for acceptance. Never accept on their behalf.
On rejection, keep the batch open and investigate the gap. After acceptance, record who accepted what and when, write
the retrospective and refresh the board.

[Writing issues](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/docs/how-to/write-an-issue.md) ·
[Coordinating batches](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/docs/how-to/coordinate-a-batch.md) ·
[Landing](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/docs/how-to/land-a-change.md) ·
[Documentation](https://github.com/A-Box-of-Scraps/hillclimb/blob/HEAD/docs/README.md)
