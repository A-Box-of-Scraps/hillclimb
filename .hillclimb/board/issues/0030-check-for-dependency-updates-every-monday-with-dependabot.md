# Check for dependency updates every Monday with Dependabot

- Status: cancelled

## Problem

Maintainers have to check the distribution's Python dependencies, GitHub Actions and mise tool versions separately. It's
easy to miss updates. The repository has no Dependabot configuration.

## Goal

Have Dependabot check supported dependencies every Monday and open pull requests for review.

## Acceptance criteria

- `.github/dependabot.yml` schedules weekly Monday checks for the uv project in `/hillclimb` and GitHub Actions at `/`.
- Updates to the distribution keep `pyproject.toml` and `uv.lock` consistent. Update PRs run the existing CI checks.
- Record any remaining manual checks in the issue resolution. GitHub doesn't list mise as a supported ecosystem.
  Updating `jdx/mise-action` does not update the tools pinned in `mise.toml`.

## Verification

Run the repository gate. Once the configuration is on `main`, check GitHub's Dependabot logs for both update jobs.
Confirm that they discover the intended files and run on Monday. A successful check may find nothing to update. For a uv
update PR, verify `uv sync --project hillclimb --locked` and inspect the CI results.

## Approach

```yaml
version: 2
updates:
  - package-ecosystem: uv
    directory: /hillclimb
    schedule:
      interval: weekly
      day: monday

  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
      day: monday
```

## References

- [Distribution](../../../hillclimb/pyproject.toml) and [lockfile](../../../hillclimb/uv.lock)
- [Development tools](../../../mise.toml) and [workflows](../../../.github/workflows/)
- [Dependabot options and supported ecosystems](https://docs.github.com/en/code-security/dependabot/working-with-dependabot/dependabot-options-reference)

## Resolution

[Issue 0031](0031-migrate-dependency-updates-from-dependabot-to-renovate.md) superseded this approach. Commit `f3478cf`
scheduled both Dependabot jobs and Dependabot proposed an Actions update (`f64d4d8`). The migration removed the jobs
later that day, before we could verify a Monday run. Renovate now covers those dependencies and the tools pinned in
`mise.toml`.
