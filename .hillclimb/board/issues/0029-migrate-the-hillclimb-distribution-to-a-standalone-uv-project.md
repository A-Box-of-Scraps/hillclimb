# Migrate the Hillclimb distribution to a standalone uv project

- Status: open

## Problem

The distributed scripts declare dependencies inline. Running a command through uv works, but an editor inspecting the
shared modules has no single environment containing their dependencies. Hillclimb's own development setup supplies one.
Consumers do not get it.

In a consumer with Ruff targeting Python 3.12, open `.hillclimb/scripts/documents.py`. The editor reports missing
`markdown_it` and `markdown_it.token` imports. Ruff rejects `except ValueError, OSError:` even though Hillclimb requires
Python 3.15. Raising the consumer's Python target would hide a real compatibility check for its own code.

## Goal

Ship Hillclimb as a self-contained uv project under `.hillclimb/`. Give the scripts and editors one reproducible Python
environment without making the host project adopt Hillclimb's Python version, dependencies or tooling.

## Acceptance criteria

- The distribution declares its Python requirement and runtime dependencies in one `pyproject.toml` and ships a
  cross-platform `uv.lock`. The scripts no longer maintain separate inline dependency lists.
- From the repository root, `uv sync --project .hillclimb --locked` creates an ignored local environment on Linux, macOS
  and Windows. No shell activation, global package installation or Hillclimb maintainer setup is required.
- With that environment selected, BasedPyright resolves imports across the scripts and Ruff accepts Hillclimb's syntax.
  The host's Python target, dependency files, lockfile and virtual environment remain unchanged.
- All five public commands use the project environment, including calls from landing to the gate and from the gate to
  validation. Consumer checks still run from the repository root with the consumer's tools.
- Installation and upgrade instructions, agent skills and examples use the new workflow. Upgrades preserve local gate
  checks and explain how to migrate customized script invocations.

## Verification

Extend the consumer regression test to cover both a non-Python repository and a Python project targeting 3.12 with its
own environment. Start from the distribution alone. Sync twice with the lock enforced and check that Git reports no
generated changes. Run the existing authoring, validation, gate and landing scenario on each supported platform.

Run Ruff and BasedPyright against the installed scripts. Confirm that Ruff still rejects the same exception syntax in a
host file targeting 3.12. Have a consumer gate check report its working directory and interpreter to catch accidental
use of Hillclimb's environment.

## References

- [Distributed scripts](../../../hillclimb/scripts/)
- [Maintainer environment setup](../../../mise.toml)
- [Consumer workflow test](../../../tests/test_consumer.py)
- [uv project environments](https://docs.astral.sh/uv/concepts/projects/layout/)

## Resolution

The distribution now ships a standalone uv project and lockfile. The maintainer setup still uses mise. Landing runs the
locked project after rebasing, validation uses the gate's interpreter and consumer checks use the caller's tools.

On Linux, `mise run gate -- --target origin/main` passed all 45 tests. Both consumer fixtures synced twice without Git
changes, passed BasedPyright and Ruff, rejected an incomplete result and published the correction to a disposable
remote. The Python 3.12 host retained its environment, lockfile and syntax checks. Wheel-only dry runs resolved all nine
locked dependencies for Linux x64, Windows x64 and macOS on Intel and Apple Silicon.

Pending: confirm the native macOS and Windows consumer jobs in CI before closing this issue.
