# Template rules

Each `.hillclimb/templates/*.yaml` file describes one fixed document or collection. The filename stem is the template
key, used by `new.py` and cross-document rules. The display name can differ. The loader reads every template, even for
targeted validation. Unknown schema fields are errors.

## A small collection

Here's a complete example for `.hillclimb/templates/trial.yaml`. The referenced `issue` template must exist.

```yaml
name: Trial
path: trials/*.md
naming: sequential
title:
  required: true
metadata:
  - name: Result
    choices: [pending, passed, failed]
    default: pending
    required: true
sections:
  - name: Issues
    required: true
    links:
      template: issue
      minimum: 1
  - name: Evidence
    required_when:
      Result: [passed, failed]
```

`uv run --project .hillclimb --locked .hillclimb/scripts/new.py trial "Restart offline"` creates
`trials/0001-restart-offline.md` in an empty collection. The skeleton includes `- Result: pending` and an empty `##
Issues`. Add a relative Markdown link to an actual issue. Change the result to `passed` and validation now requires a
nonempty `## Evidence` too. Editing metadata doesn't regenerate the skeleton.

## Discovery and naming

- `name` and `path` are required. Paths are relative to the installation and cannot contain `..` components. Root-level
  `required: true` means at least one match must exist on full validation. A file matching multiple templates is an
  error.
- Use a literal path for a singleton, `folder/*.md` for one collection or `folder/**/*.md` for a recursive one. Creation
  checks the resolved destination against the installation and pattern. Discovery only checks matching files. A stray
  file in an unrecognized directory isn't a validated document.
- `naming: slug` requires a lowercase, hyphen-separated slug. `sequential` prepends a positive numeric ID of at least
  four digits and a hyphen. IDs are unique within a template, including across nested folders. Automatic allocation uses
  the highest existing ID plus one, not the first gap. Omitting `naming` skips the filename convention check.
- `description` and `guidance` explain intent. They don't become prose in generated documents.

## Fields and conditions

| Rule                                        | Effect                                                                                                                                                                                    |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `title`, `introduction`                     | Content rules with optional `required` and `guidance`.                                                                                                                                    |
| `metadata`, `sections`                      | Lists of named fields. Names must be unique within each list.                                                                                                                             |
| `required: true` on a field                 | Require a nonempty value or body. Otherwise optional by default.                                                                                                                          |
| `required_when`                             | A single metadata name mapped to a nonempty list of triggering values. Don't combine with unconditional `required: true`.                                                                 |
| `links`                                     | Require local links to one named template in that field. Minimum defaults to one and must be positive.                                                                                    |
| Metadata only: `type`, `choices`, `default` | Text by default, or `date` for a real `YYYY-MM-DD` date. Choices restrict values. Defaults populate new skeletons, not existing documents. Quote YAML values that need to remain strings. |

## What counts in the Markdown?

A top-level H1 supplies the title. Metadata comes from the first paragraph of a top-level bullet before the first
top-level H2, for example `- Result: passed`. A named top-level H2 begins a section. A heading alone doesn't supply its
body. A fenced example doesn't declare fields. Extra prose and unrecognized headings aren't a schema error. Misspelling
a required heading still leaves it missing.

Local links and image paths are checked for existence, not for valid heading fragments. External destinations aren't
fetched. For a typed link rule, the validator counts distinct matching local document paths. Repeating one link doesn't
raise the count. Images don't count. Other local document links in that field must match the specified template too.

## Where the schema ends

A new template participates in creation and validation. It doesn't acquire a board or custom relationship rules. The
[board renderer](../../hillclimb/scripts/board.py) knows the numbered `batch` collection and its fields.
[Validation](../../hillclimb/scripts/validate.py) knows the reciprocal links for `decision`. Change those conventions
together with their consumers.

[Shipped templates](../../hillclimb/templates/) · [Schema](../../hillclimb/scripts/templates.py) ·
[Markdown reader](../../hillclimb/scripts/documents.py) ·
[Adapt a status and test the board](../how-to/adapt-hillclimb.md)
