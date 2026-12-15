<!-- Based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). -->

# Changelog

## [Unreleased]

## [0.2.0] - 2026-12-15

### Changed

- **Upgrading from 0.1.0?** Hillclimb's five scripts now share one locked uv project. From your repository root, run `uv
  sync --project .hillclimb --locked`. Update your commands to select that project, for example `uv run --project
  .hillclimb --locked .hillclimb/scripts/validate.py`. If you customized `gate.py`, see the upgrade guide in this
  release before replacing any checks.
- Select `.hillclimb/.venv` in your editor so BasedPyright can resolve the scripts' imports. Ruff reads Hillclimb's
  Python target from `.hillclimb/pyproject.toml`, so your project can keep its own.
- `land.py` checks the locked environment again after rebasing. The gate runs document validation with Hillclimb's
  Python and your checks from the repository root with your tools.
- Release archives now carry the release version in both `hillclimb/pyproject.toml` and `hillclimb/uv.lock`.

### Added

- The gate flags changes to `.hillclimb/pyproject.toml` and `.hillclimb/uv.lock` for review.
- CI tests the full installation and landing workflow on Linux, macOS and Windows, both in a non-Python repository and
  in a Python 3.12 project with its own environment.
- Dependabot checks Hillclimb's uv dependencies and GitHub Actions every Monday.

## [0.1.0] - 2026-12-14

### Added

- Hillclimb gives humans and AI agents a way to work on issues they can verify independently. Group related issues into
  a batch so a human can try the combined result and decide whether it solves the original problem.
- Six editable YAML templates cover project briefs, architecture, research, decisions, issues and batches. `new.py`
  creates Markdown records from them and `validate.py` checks required fields, filenames and links.
- `board.py` shows available, assigned and blocked batches. Validation flags a stale board when assignments or statuses
  change.
- `gate.py` runs your project's checks against a Git baseline and highlights changes to files you want to review, such
  as tests.
- `land.py` verifies and pushes one change at a time. It supports dry runs, coordinates across worktrees and reruns
  checks if the target branch advances. You can configure the Git remote, target branch and retry policy.
- Tutorials and worked examples walk through a first improvement and a first batch. Guides cover installation,
  customization and upgrades that preserve local changes.
- Two agent skills, `install-hillclimb` and `use-hillclimb`, cover setup, upgrades and day-to-day work.
- ZIP and tar.gz archives bundle the scripts, templates, documentation, agent skills, changelog and license.
