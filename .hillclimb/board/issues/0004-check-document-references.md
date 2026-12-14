# Detect broken references and conflicting document identities

- Status: resolved

## Problem

Two branches can independently create different files with the same issue number. Git can integrate both without a
conflict. A link can also point to an existing document of the wrong kind.

## Goal

Detect broken or ambiguous relationships in the combined repository before they mislead another contributor.

## Acceptance criteria

- Validate filenames and reject duplicate sequential IDs within a collection. Gaps and reuse of a number across
  different collections are valid.
- Check local file links relative to the source document, including files elsewhere in the repository. Do not fetch
  external URLs.
- Check the target template and minimum count declared by a link rule. A batch must link to at least one issue in its
  Issues section.
- Check decision supersession in both directions. Report the documents involved and the missing or incorrect
  relationship.

## Verification

In a temporary copy, duplicate an issue number under another slug, break a relative link and replace a batch's issue
links with a link to a research note. Confirm each change fails independently. Create two decisions with a one-way
supersession link, observe the failure, then add the reciprocal link and recheck.

## Dependencies

- [Validate Markdown documents](0003-validate-markdown.md)

## References

- [Batch template](../../../hillclimb/templates/batch.yaml)
- [Decision template](../../../hillclimb/templates/decision.yaml)
- Project owner discussion on independent ID allocation and reciprocal links.

## Resolution

The validator checks local references, collection IDs, typed links and reciprocal decision links. Tests rejected
duplicate IDs, wrong document types and one-way supersession. Breaking a batch link in the demonstration reported the
missing file, and restoring it returned the error count to zero.
