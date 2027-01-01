# Remove the generated BOARD.md summary

- Status: resolved

## Problem

With this issue open and no active batches, `BOARD.md` reports one open issue but leaves both Available and Assigned
empty. A human still has to look elsewhere to see what needs doing. An agent can find the exact records directly with
`rg -n --heading '^- Status: (open|blocked)$' .hillclimb/board`.

The summary also adds work. Opening this issue makes the tracked file stale. Validation checks it, and landing has
special handling for conflicts, regeneration and refresh commits.

## Goal

Use issue and batch records directly. No contributor or tool should need to maintain a generated Markdown summary.

## Acceptance criteria

- Remove `.hillclimb/board/BOARD.md` from this repository and retire `board.py` from both the distributed scripts and
  this project's installation.
- Validation and the gate work without a summary, including with open or blocked batches. Invalid records and broken
  links still fail validation.
- Landing neither regenerates nor commits a summary and treats conflicts like any other file conflict.
- Current documentation and agent instructions point to the records instead of asking contributors to read or refresh a
  summary.

## Verification

In this repository and a fresh consumer project, check that an open issue and an assigned active batch can be found
directly. Change their statuses and run validation without regenerating anything. Check that a broken issue link still
fails. In the landing tests, rebase independent record changes and verify that no summary file or refresh commit
appears. Run the project gate.

## Constraints

Keep existing issue and batch paths, metadata and history. Do not build a replacement report, query tool or hosted
multi-project website as part of this issue.

## References

- [Original board generation](0006-generate-the-coordination-board.md)
- [Board handling during landing](0033-keep-the-generated-board-consistent-during-landing.md)
- [Status counts](0034-show-issue-and-batch-status-counts-on-the-board.md)

## Resolution

Removed the generated summary and its generator from the repository and distribution. Validation now checks the records
directly. Landing stops on conflicts without rewriting files or creating refresh commits. The guides and agent skill
show how to search the records.

In disposable copies of this repository and a fresh installation, the search found an open issue and an assigned batch,
then both after changing their status to blocked. Validation passed in both states and rejected a broken issue link.
Neither installation created a summary.

The repository gate passed 44 tests, including a rebase of independent batches with no extra commit and a conflict in a
legacy `BOARD.md` that stopped before the gate.
