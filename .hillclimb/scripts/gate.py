# /// script
# requires-python = ">=3.15"
# dependencies = []
# ///

"""Verification policy for the Hillclimb repository."""

from checks import Gate, run


def verify(gate: Gate) -> None:
	_ = gate.check("Documents and board", ["uv", "run", ".hillclimb/scripts/validate.py"])
	_ = gate.check("Formatting", ["mise", "exec", "--", "ruff", "format", "--check", "."])
	_ = gate.check("Lint", ["mise", "exec", "--", "ruff", "check", "."])

	# Only type checking and the test suite need the development environment.
	if not gate.check("Development environment", ["mise", "run", "setup"]):
		return
	_ = gate.check("Source types", ["mise", "exec", "--", "basedpyright"])
	_ = gate.check("Installed types", ["mise", "exec", "--", "basedpyright", "--project", ".hillclimb"])
	_ = gate.check(
		"Tests",
		["uv", "run", "--no-project", "--python", ".venv", "python", "-m", "unittest", "discover", "-s", "tests"],
	)


if __name__ == "__main__":
	run(
		verify,
		review_paths=(
			"hillclimb",
			"tests",
			"mise.toml",
			"ruff.toml",
			"pyrightconfig.json",
			".hillclimb/pyrightconfig.json",
		),
	)
