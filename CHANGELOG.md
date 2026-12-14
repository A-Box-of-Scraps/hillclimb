<!-- Based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). -->

# Changelog

## [Unreleased]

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
