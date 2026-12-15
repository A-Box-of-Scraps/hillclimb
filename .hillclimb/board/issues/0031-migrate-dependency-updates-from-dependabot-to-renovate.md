# Migrate dependency updates from Dependabot to Renovate

- Status: open

## Problem

Dependabot checks the distribution's uv dependencies and GitHub Actions every Monday. Renovate is installed, but regular
updates won't start until its onboarding PR merges. Merging that PR as proposed would leave both bots checking the same
dependencies, and the proposed configuration doesn't specify a Monday schedule.

## Goal

Use Renovate as the only bot proposing routine dependency updates, keeping the weekly Monday cadence.

## Acceptance criteria

- Renovate proposes routine updates on Mondays for the uv project in `hillclimb/` and GitHub Actions workflows.
- Dependabot no longer schedules version updates. GitHub's security alerts and security updates remain unchanged.
- Python dependency updates keep the relevant `pyproject.toml` and `uv.lock` consistent. Update PRs run the existing CI.
- Record whether Renovate also manages `mise.toml` and the separate uv project in `.hillclimb/`. The onboarding preview
  detects both, but neither is part of the current Dependabot schedule.

## Verification

Review the configuration and detected files in the onboarding PR. Check that the migration removes both Dependabot jobs.
Run the repository gate.

After onboarding, check Renovate's logs or Dependency Dashboard for the expected files and confirm the Monday schedule
in the effective configuration. No PR is expected when everything is current. On the first Python update PR, run `uv
sync --project hillclimb --locked` (or use `.hillclimb` for the tooling project) and check CI.

## References

- [Renovate onboarding PR #2](https://github.com/A-Box-of-Scraps/hillclimb/pull/2)
- [Issue 0030: Check for dependency updates every Monday with Dependabot](0030-check-for-dependency-updates-every-monday-with-dependabot.md)
