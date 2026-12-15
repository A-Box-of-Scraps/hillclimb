# Project configuration

The gate and landing commands read **`.hillclimb/config.toml`** from the project containing the installed scripts,
regardless of the caller's working directory. Missing file, empty file and omitted settings all select defaults. No
user-level configuration is merged. [The example file](../../hillclimb/config.example.toml) has no effect until copied
or renamed.

```toml
[git]
remote = "origin"
# target = "main"

[land]
lock_timeout_seconds = 600
retry_delays_seconds = [1, 3, 10]
retry_jitter = 0.2
```

## Git

| Setting      | Default    | Meaning                                                                                                                                          |
| ------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `git.remote` | `"origin"` | Remote name. Landing requires a configured Git remote, not a URL or filesystem path. The standalone gate reads local refs without contacting it. |
| `git.target` | Omitted    | Short branch name, such as `"release/v2"`. Don't prefix it with the remote or `refs/heads/`.                                                     |

Target selection, in order:

1. `--target` on this invocation.
2. `git.target` in the project file.
3. The selected remote's **locally recorded** default branch, via `refs/remotes/<remote>/HEAD`.

The last step doesn't guess `main` or ask the server. If the record is missing, supply a target or fetch the remote and
record its default, for example `git fetch origin` followed by `git remote set-head origin --auto`.

The [gate](commands.md#gatepy) can also take a local revision on its command line. That doesn't make `HEAD` a valid
landing branch. There is no `--remote` flag. Recheck the remote as well as the branch when reviewing a configuration
change.

## Landing

| Setting                     | Default      | Meaning                                                                                                                              |
| --------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| `land.lock_timeout_seconds` | `600`        | Positive seconds to wait for the local integration lock on each acquisition. Not a time limit on the gate, network or whole command. |
| `land.retry_delays_seconds` | `[1, 3, 10]` | Non-negative seconds, one entry per retry after a confirmed competing advance. The initial attempt is separate.                      |
| `land.retry_jitter`         | `0.2`        | Fraction from 0 to 1. Multiply each delay by a random factor between `1 - jitter` and `1 + jitter`.                                  |

With the defaults there are at most four attempts. The first wait is between 0.8 and 1.2 seconds. Set jitter to `0` for
the specified delays, use `[0]` for one immediate retry, or `[]` for no retries. A failed gate doesn't consume the next
delay. It stops the landing.

## Invalid settings

Unknown keys or tables, malformed TOML and invalid values stop the gate or landing, including a dry run. Times may be
integers or fractions, must be finite and must fit the platform timeout range even with jitter. Booleans aren't numbers.
A command-line target doesn't excuse a malformed config.

`validate.py` checks documents, not this file. To exercise configuration and local target resolution, run `uv run
--project .hillclimb --locked .hillclimb/scripts/gate.py` in a trusted checkout. That also executes the project checks.
For the actual remote destination use `uv run --project .hillclimb --locked .hillclimb/scripts/land.py --dry-run`.

[Configuration loader](../../hillclimb/scripts/config.py) ·
[Define gate policy in Python](../how-to/define-your-gate.md)
