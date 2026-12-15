# Which Hillclimb directory?

| In this repository                 | What lives there                                              | Who it's for                                        |
| ---------------------------------- | ------------------------------------------------------------- | --------------------------------------------------- |
| [`docs/`](../README.md)            | Human documentation                                           | Anyone learning the method or using the tools       |
| [`hillclimb/`](../../hillclimb/)   | A standalone uv project, YAML templates and an example config | Projects adopting the implementation                |
| [`.hillclimb/`](../../.hillclimb/) | Our installed snapshot, local policy and working knowledge    | People and agents building Hillclimb itself         |
| [`tests/`](../../tests/)           | Trials of the distribution in temporary projects              | Contributors checking changes to the implementation |

An adopting project needs only the **contents** of `hillclimb/`, copied to `.hillclimb/` in its own repository. Keep the
[license](../../LICENSE). No dependency on our development tasks, Git hooks or CI configuration is implied.

## Inside an installation

Paths below are relative to the consumer's `.hillclimb/`. Authored documents and generated files appear as needed.

| Path                               | Role                                                                                                |
| ---------------------------------- | --------------------------------------------------------------------------------------------------- |
| `pyproject.toml`                   | Python requirement, runtime dependencies and editor settings for the scripts.                       |
| `uv.lock`                          | Exact dependency versions. Commit this file alongside `pyproject.toml`.                             |
| `.venv/`                           | Local environment created by `uv sync --project .hillclimb --locked`. Git ignores it.               |
| `scripts/`                         | [Five commands](commands.md) and their helpers. Edit `gate.py` to define project policy.            |
| `templates/*.yaml`                 | [Document rules and authoring guidance](templates.md). Local changes affect existing documents too. |
| `config.example.toml`              | Commented defaults. The scripts don't read this file.                                               |
| `config.toml`                      | Optional [Git and landing settings](configuration.md) owned by the project.                         |
| `metadata.yaml`                    | Optional installation record maintained by the project, not runtime settings.                       |
| `research/`, `arch/`, `decisions/` | Purpose, evidence, current design and decisions. See [document lifecycles](documents.md).           |
| `board/issues/`, `board/batches/`  | Source records of work.                                                                             |
| `board/BOARD.md`                   | Generated view of active batches. Change the records, then regenerate.                              |

## Which revision am I running?

Read the installed `metadata.yaml` if present. Our [record](../../.hillclimb/metadata.yaml) identifies the upstream
repository and commit we started from. It doesn't mean the current files are identical. Compare the distribution at that
commit with the installed files to identify local edits.

For instance, our [installed gate](../../.hillclimb/scripts/gate.py) runs the repository checks through mise. The
[distributed gate](../../hillclimb/scripts/gate.py) starts with document validation. Editing a file in `hillclimb/`
doesn't change the installed copy.

These pages describe the **distribution**. Check the installed scripts' `--help` for the commands available in your
project.

[Install a snapshot](../how-to/install-hillclimb.md) · [Compare and upgrade snapshots](../how-to/upgrade-hillclimb.md)
