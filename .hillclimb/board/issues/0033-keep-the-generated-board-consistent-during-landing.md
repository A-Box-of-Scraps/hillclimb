# Keep the generated board consistent during landing

- Status: open

## Problem

Two contributors can change independent records and still edit the same line of BOARD.md. A rebase can stop for a
decision that requires no judgment. It can also merge identical edits cleanly and leave the board out of date.

## Goal

Land a verified commit whose board reflects the combined records without asking anyone to reconcile generated text.

## Acceptance criteria

- Landing handles conflicts limited to the generated board. Conflicts in source records still stop the rebase.
- Check the board before verification even without a conflict, including on retries and when no rebase was needed.
- If regeneration changes the board, commit only that change as `chore(hillclimb): refresh BOARD.md`. Otherwise keep the
  candidate unchanged.
- Dry runs remain read-only. Never push a failed regeneration or a commit other than the verified candidate.

## Verification

Use a local remote and diverging branches. Exercise conflicting boards, a stale clean merge and a genuine record
conflict. Compare the gated and pushed commits and regenerate the board to check for a clean tree.

## References

- [Landing script](../../../hillclimb/scripts/land.py)
