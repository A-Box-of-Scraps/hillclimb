# /// script
# requires-python = ">=3.15"
# dependencies = []
# ///

"""Verification policy for the Hillclimb repository."""

from checks import Gate, run


def verify(gate: Gate) -> None:
	_ = gate.check("Repository checks", ["mise", "run", "check"])


if __name__ == "__main__":
	run(
		verify,
		review_paths=(
			"hillclimb",
			"tests",
			"mise.toml",
			"dprint.json",
			"ruff.toml",
			"pyrightconfig.json",
			".hillclimb/pyrightconfig.json",
		),
	)
