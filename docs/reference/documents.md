# Document types and lifecycles

Paths are relative to the installed `.hillclimb/`. The links go to the shipped rules, including authoring guidance and
the exact fields required at each stage. The first argument to [new.py](commands.md#newpy) is the linked name.

| Template                                                    | Path                     | Question it answers                                         |
| ----------------------------------------------------------- | ------------------------ | ----------------------------------------------------------- |
| [project](../../hillclimb/templates/project.yaml)           | `research/PROJECT.md`    | Why does the project exist, and where does it stop?         |
| [architecture](../../hillclimb/templates/architecture.yaml) | `arch/ARCH.md`           | Where do I look to understand or change the current system? |
| [research](../../hillclimb/templates/research.yaml)         | `research/notes/**/*.md` | What did we learn, how did we find out and how sure are we? |
| [decision](../../hillclimb/templates/decision.yaml)         | `decisions/*.md`         | Who made a consequential choice, and why?                   |
| [issue](../../hillclimb/templates/issue.yaml)               | `board/issues/*.md`      | What's the gap, and how can we tell when it's closed?       |
| [batch](../../hillclimb/templates/batch.yaml)               | `board/batches/*.md`     | What combined outcome will a human evaluate?                |

## Current knowledge

**Project** is the only required document in a fresh installation. Keep purpose and boundaries current. **Architecture**
is optional. Add it when navigating the system takes explanation, and update it with the changes that would otherwise
make the map misleading.

**Research** notes use descriptive slugs and can live in subdirectories. Keep useful evidence, including negative
findings. Remove obsolete instructions and resolved questions. Record a consequential choice separately from the
evidence that informed it.

## Decisions

Record one approved choice, its date and the accountable human. Preserve the reasoning. To replace a decision, create
another one. Link from the new record's `Supersedes` to the old one and back through `Superseded by`. The validator
checks both ends, including when you select just one of the files.

## Work records

Issues, batches and decisions use separate numbered collections. Keep established paths stable. The status values below
describe the shipped templates, not a workflow engine. Edit the Markdown directly.

| Record | Status                      | What it means                                                                         |
| ------ | --------------------------- | ------------------------------------------------------------------------------------- |
| Issue  | `open` (default), `blocked` | Work remains, or needs an external prerequisite.                                      |
| Issue  | `resolved`, `cancelled`     | Record a resolution with the outcome and evidence, or why work stopped.               |
| Batch  | `open` (default), `blocked` | Active. Omit `Responsible` until a human takes ownership.                             |
| Batch  | `accepted`                  | Record the responsible human, who accepted, when, the resolution and a retrospective. |
| Batch  | `cancelled`                 | Explain why in the resolution.                                                        |

A batch's **Issues** section must link to at least one issue. Add or drop links as the investigation develops. A
rejected demonstration can leave the batch open with additional issues. Regenerate the [board](commands.md#boardpy)
after changes to active work, including assignment and acceptance.

The validator can check that `Accepted by` has content and `Accepted on` is a real date. It can't check that a human saw
the result. It also doesn't enforce a sequence of status changes, resolve linked issues, or prevent two active batches
from claiming the same issue. Those are coordination decisions.

[What to preserve](../explanation/project-knowledge.md) · [Write an issue](../how-to/write-an-issue.md) ·
[Coordinate a batch](../how-to/coordinate-a-batch.md)
