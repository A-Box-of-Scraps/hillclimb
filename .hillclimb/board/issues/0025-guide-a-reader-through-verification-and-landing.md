# Guide a reader through verification and landing

- Status: resolved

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

## Resolution

Ran the [gate example](../../../docs/how-to/define-your-gate.md) and
[landing rehearsal](../../../docs/how-to/land-a-change.md) with a local bare remote. The default gate accepted the
truncated file. The project check rejected it and both remote branch tips stayed put. After the correction, the verified
HEAD matched `stage/rehearsal` and `stage/main` still held the initial commit. Compared the command reference with all
five help screens and exercised the configured remote and target.
