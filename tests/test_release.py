"""Exercise release preparation and packaging in a disposable repository."""

import os
import shutil
import subprocess
import sys
import unittest
from datetime import UTC, datetime
from functools import cached_property
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import override
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github/scripts/release.py"
HEADER = "# Changelog\n\n## [Unreleased]\n\n"
CHANGES = "### Added\n\n- One feature.\n\n### Fixed\n\n- One bug.\n"
HISTORY = "## [0.0.1] - 2026-01-01\n\n- A previous release.\n"


class ReleaseTests(unittest.TestCase):
	@cached_property
	def repo(self) -> Path:
		return Path(self.enterContext(TemporaryDirectory()))

	@property
	def changelog(self) -> Path:
		return self.repo / "CHANGELOG.md"

	@property
	def notes(self) -> Path:
		return self.repo / "notes.md"

	@override
	def setUp(self) -> None:
		self.git("init", "-q")
		self.git("config", "user.name", "Test")
		self.git("config", "user.email", "test@example.com")
		self.git("commit", "-qm", "Initial", "--allow-empty")

	def git(self, *args: str) -> None:
		_ = subprocess.run(["git", *args], cwd=self.repo, check=True)

	def prepare(self, *args: str) -> subprocess.CompletedProcess[str]:
		return subprocess.run(
			[sys.executable, SCRIPT, "--notes", self.notes, *args],
			cwd=self.repo,
			capture_output=True,
			text=True,
			check=False,
		)

	def test_first_release_moves_only_unreleased_changes(self) -> None:
		self.git("tag", "unrelated")
		_ = self.changelog.write_text(HEADER + CHANGES + "\n" + HISTORY)
		result = self.prepare("--version", "", "--bump", "major")
		self.assertEqual(result.returncode, 0, result.stderr)
		self.assertEqual(result.stdout.strip(), "0.1.0")
		self.assertEqual(self.notes.read_text(), CHANGES)
		heading = f"## [0.1.0] - {datetime.now(UTC).date()}\n\n"
		self.assertEqual(self.changelog.read_text(), HEADER + heading + CHANGES + "\n" + HISTORY)

	def test_bumps_from_highest_semver_unless_overridden(self) -> None:
		for tag in ("v1.9.9", "1.10.2", "nightly"):
			self.git("tag", tag)
		for bump, version, expected in (
			("patch", "", "1.10.3"),
			("minor", "", "1.11.0"),
			("major", "", "2.0.0"),
			("major", "1.12.0-rc.1", "1.12.0-rc.1"),
			("patch", "v2.0.0", "2.0.0"),
		):
			with self.subTest(bump=bump, version=version):
				_ = self.changelog.write_text(HEADER + CHANGES)
				result = self.prepare("--bump", bump, "--version", version)
				self.assertEqual(result.returncode, 0, result.stderr)
				self.assertEqual(result.stdout.strip(), expected)
				self.assertEqual(self.notes.read_text(), CHANGES)

	def test_package_ships_the_release_version_and_matching_lock(self) -> None:
		project = self.repo / "hillclimb"
		project.mkdir()
		for name in ("pyproject.toml", "uv.lock"):
			_ = shutil.copyfile(ROOT / "hillclimb" / name, project / name)
		for name in ("LICENSE", "docs/example", "skills/example"):
			path = self.repo / name
			path.parent.mkdir(exist_ok=True)
			path.touch()
		_ = self.changelog.write_text(HEADER + CHANGES)
		self.git("add", ".")
		self.git("commit", "-qm", "Prepare distribution")

		version = "1.2.3-rc.1"
		result = self.prepare("--version", version)
		self.assertEqual(result.returncode, 0, result.stderr)
		_ = subprocess.run(
			["bash", SCRIPT.with_name("package-release.sh")],
			cwd=self.repo,
			env={**os.environ, "VERSION": result.stdout.strip()},
			capture_output=True,
			check=True,
		)
		with ZipFile(self.repo / f"hillclimb-{version}.zip") as archive:
			archive.extractall(self.repo / "unpacked")
		shipped = self.repo / "unpacked" / f"hillclimb-{version}" / "hillclimb"
		self.assertIn('version = "1.2.3rc1"', (shipped / "pyproject.toml").read_text())
		_ = subprocess.run(["uv", "lock", "--check"], cwd=shipped, capture_output=True, check=True)

	def test_rejects_bad_versions_and_missing_notes_before_writing(self) -> None:
		self.git("tag", "v1.0.0")
		for version, changelog in (
			("1.0.0", HEADER + CHANGES),
			("1.2", HEADER + CHANGES),
			("", HEADER + HISTORY),
			("", HISTORY),
		):
			with self.subTest(version=version, changelog=changelog):
				_ = self.changelog.write_text(changelog)
				result = self.prepare("--version", version)
				self.assertNotEqual(result.returncode, 0)
				self.assertEqual(self.changelog.read_text(), changelog)
				self.assertFalse(self.notes.exists())
