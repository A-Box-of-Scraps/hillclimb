# /// script
# requires-python = ">=3.15"
# dependencies = []
# ///

"""Edit this file to define what a candidate must pass in this project."""

from checks import Gate, run


def verify(gate: Gate) -> None:
	_ = gate.check("Hillclimb documents", ["uv", "run", ".hillclimb/scripts/validate.py"])
	# Add commands with gate.check or Python conditions with gate.require.
	# Use gate.context.target and the commit IDs for target-specific checks.


if __name__ == "__main__":
	run(verify, review_paths=("tests",))
