# Detect incomplete documents without restricting extra content

- Status: resolved

## Problem

A contributor can mark a document complete while omitting its verification
procedure, leaving a required section empty or putting a heading inside a code
example. There is no mechanical check for these mistakes.

## Goal

A contributor can run a read-only check and locate structural errors without
having to adopt a rigid writing style.

## Acceptance criteria

- `validate.py` checks the whole installation by default and accepts paths for
  targeted checks. Identify files, relevant fields and line numbers where available.
  Return zero on success and non-zero on failure.
- Match document paths using template globs, including flat and nested notes.
  Ignore unmatched files, reject ambiguous matches and report absent required documents.
- Recognize a Markdown title, top-level list metadata and exact level-two
  section names. Reject duplicate declared fields and sections, invalid choices,
  invalid calendar dates and unmet conditional requirements.
- Whitespace, headings and comments alone do not satisfy required content.
  Fenced examples cannot supply document headings. Lists, tables, code,
  diagrams, links, images and short text such as `WIP` can be content.
- Permit extra sections and subsections, custom metadata and reordered sections.
  Never rewrite authored files.

## Verification

Run the validator on a temporary copy of our own documents. Then remove
Verification, hide it in a code fence and leave it empty in separate trials.
Check the relevant issue is reported each time. Restore it, reorder sections
and add a custom heading. Expect success.

Change an open issue to resolved and check that Resolution becomes mandatory.
Test an accepted batch without acceptance metadata and with an impossible
calendar date. Compare file contents before and after each run.

## Dependencies

- [Load and validate templates](0001-validate-templates.md)

## References

- [Issue template](../../../hillclimb/templates/issue.yaml)
- [Batch template](../../../hillclimb/templates/batch.yaml)
- Project owner discussion on Markdown structure and read-only validation.

## Resolution

[validate.py](../../../hillclimb/scripts/validate.py) checks parsed Markdown
against the templates. Tests rejected empty sections, headings inside examples,
invalid dates and missing conditional fields. Reordered sections and additional
headings passed. Repository files were identical before and after each check
in the batch demonstration.
