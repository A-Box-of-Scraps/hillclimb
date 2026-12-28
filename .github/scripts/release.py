"""Prepare the changelog and release notes for the reviewed distribution."""

import os
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path


def release_version() -> str:
	version = subprocess.check_output(["uv", "version", "--project", "hillclimb", "--short"], text=True).strip()
	if subprocess.check_output(["git", "tag", "--list", f"v{version}", version], text=True):
		raise ValueError(f"Version {version} has already been released")
	return version


def prepare_changelog(version: str, notes: Path) -> None:
	path = Path("CHANGELOG.md")
	changelog = path.read_text()
	section = re.search(r"^## \[Unreleased\][ \t]*\n(.*?)(?=^## |\Z)", changelog, re.MULTILINE | re.DOTALL)
	if not section or not section[1].strip():
		raise ValueError("CHANGELOG.md must have a nonempty ## [Unreleased] section")

	changes = section[1].strip()
	today = datetime.now(UTC).date()
	release = f"\n## [{version}] - {today}\n\n{changes}\n"
	rest = changelog[section.end() :]
	if rest:
		release += "\n"

	_ = notes.write_text(changes + "\n")
	_ = path.write_text(changelog[: section.start(1)] + release + rest)


if __name__ == "__main__":
	try:
		version = release_version()
		prepare_changelog(version, Path(os.environ["RUNNER_TEMP"]) / "notes.md")
	except ValueError as error:
		raise SystemExit(str(error)) from error

	# uv normalizes prereleases to aN, bN, rcN or .devN. Ignore local version labels.
	public_version = version.partition("+")[0]
	prerelease = re.search(r"(?:a|b|rc|\.dev)[0-9]+", public_version) is not None
	with Path(os.environ["GITHUB_ENV"]).open("a") as env:
		print(f"VERSION={version}", file=env)
		print(f"PRERELEASE={str(prerelease).lower()}", file=env)
