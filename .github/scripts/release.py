# /// script
# requires-python = ">=3.15"
# dependencies = ["semver>=3.0.4,<4"]
# ///

"""Prepare the changelog and print the version for the release workflow."""

import argparse
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path

from semver import Version


def release_version(tags: list[str], version: str, bump: str) -> Version:
	candidates = (tag.removeprefix("v") for tag in tags)
	versions = [Version.parse(value) for value in candidates if Version.is_valid(value)]
	if version:
		requested = Version.parse(version.removeprefix("v"))
		if requested in versions:
			raise ValueError(f"Version {requested} has already been released")
		return requested
	if not versions:
		return Version(0, 1, 0)
	return max(versions).next_version(bump)


def prepare_changelog(version: Version, notes: Path) -> None:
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


class Arguments(argparse.Namespace):
	version: str = ""
	bump: str = "patch"
	notes: Path = Path()


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	_ = parser.add_argument("--version")
	_ = parser.add_argument("--bump", choices=("major", "minor", "patch"))
	_ = parser.add_argument("--notes", required=True, type=Path)
	args = parser.parse_args(namespace=Arguments())
	tags = subprocess.check_output(["git", "tag", "--list"], text=True).splitlines()
	try:
		version = release_version(tags, args.version, args.bump)
		prepare_changelog(version, args.notes)
	except ValueError as error:
		parser.error(str(error))
	print(version)
