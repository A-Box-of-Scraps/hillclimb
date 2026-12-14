# Help readers find the right explanation

- Status: resolved

## Problem

The repository points newcomers to batches and Python scripts. Neither tells a reader where to start when they want to
understand delegation rather than operate a tool.

## Goal

Let readers choose their next question at `docs/README.md` and stop after getting a useful answer.

## Acceptance criteria

- The root README leads to the documentation homepage. The homepage groups links by reader intent, without requiring
  knowledge of Diátaxis.
- Readers can reach the explanations independently. Link only to material that exists, adding tutorials, guides and
  reference pages as they become available.

## Verification

From the repository front page, find out why a passing gate can still lead to rejection. Then start at the homepage and
find out when to use a batch. Check each local destination.

## References

- [Current introduction](../../../README.md)
- Project owner discussion on human documentation, progressive disclosure.

## Resolution

The [documentation homepage](../../../docs/README.md) is linked from the root and offers separate routes to trying,
doing and understanding the work. The passing-gate question leads to verification; the batch question leads to issues
and batches. Neither path requires reading the implementation.
