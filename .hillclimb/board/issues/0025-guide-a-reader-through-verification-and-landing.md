# Guide a reader through verification and landing

- Status: open

## Problem

The default gate checks documents. A consumer can pass it with a broken product, and a successful development check does
not tell them which commit will be pushed.

## Goal

Enable a reader to define a meaningful Python gate and land a verified change on the intended remote branch.

## Acceptance criteria

- The gate and landing guides demonstrate a rejection, a corrected candidate, dry-run inspection and safe recovery from
  a moving target or conflict.
- The command and configuration references cover the five entry points, prerequisites, effects, failure behavior,
  defaults and precedence. Distinguish project policy from enforced safeguards.

## Verification

Follow the guides against a disposable remote. Show that a failed gate leaves the target unchanged and the corrected
candidate lands on the configured branch. Check the reference against the shipped scripts and example.

## References

- [Consumer trial](../../../tests/test_consumer.py)
- Project owner discussion on human documentation, project-specific checks.
