# Catch template mistakes before using them

- Status: resolved

## Problem

The six YAML templates describe our documents, but nothing checks the
templates themselves. A misspelled requirement could silently weaken validation.

## Goal

An author can tell whether a collection of templates is usable before creating
or checking documents.

## Acceptance criteria

- The six independent templates load without an external registry. A template's
  filename stem identifies it. Paths are relative to the installed Hillclimb directory.
- Invalid YAML, duplicate keys, unknown properties, duplicate field names and
  incorrect value types produce actionable errors.
- Reject inconsistent rules, including defaults outside the allowed choices,
  conditions on unknown metadata and links to unknown templates.
- Omitted requirements are optional. A top-level requirement applies to the
  document itself, not to every field.

## Verification

Load all six templates. In isolated copies, change `required` to `requierd`,
duplicate a field, set an invalid status default and reference a missing
template. Check each failure identifies the template and offending rule.
Add a valid seventh template and confirm it is discovered without code changes.

## References

- [Project template](../../../hillclimb/templates/project.yaml) defines a required document.
- [Batch template](../../../hillclimb/templates/batch.yaml) exercises conditional fields and typed links.
- Project owner discussion on template validation: strict specifications, permissive documents.

## Resolution

Both commands load the same templates. The safe YAML reader rejects duplicate
keys, and the schema checks field types, conditions, defaults and link targets.
The test suite rejected eight invalid templates and discovered a seventh valid
template without a registry change.
