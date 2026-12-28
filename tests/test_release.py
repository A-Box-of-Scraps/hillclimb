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
		project = self.repo / "hillclimb"
		project.mkdir()
		_ = (project / "pyproject.toml").write_text('[project]\nname = "hillclimb"\nversion = "1.2.3"\n')

	def git(self, *args: str) -> None:
		_ = subprocess.run(["git", *args], cwd=self.repo, check=True)

	def prepare(self) -> subprocess.CompletedProcess[str]:
		return subprocess.run(
			[sys.executable, SCRIPT],
			env={**os.environ, "RUNNER_TEMP": str(self.repo), "GITHUB_ENV": str(self.repo / "env")},
			cwd=self.repo,
			capture_output=True,
			text=True,
			check=False,
		)

	def test_releases_project_version_and_moves_only_unreleased_changes(self) -> None:
		self.git("tag", "v1.0.0")
		_ = self.changelog.write_text(HEADER + CHANGES + "\n" + HISTORY)
		result = self.prepare()
		self.assertEqual(result.returncode, 0, result.stderr)
		self.assertEqual((self.repo / "env").read_text(), "VERSION=1.2.3\nPRERELEASE=false\n")
		self.assertEqual(self.notes.read_text(), CHANGES)
		heading = f"## [1.2.3] - {datetime.now(UTC).date()}\n\n"
		self.assertEqual(self.changelog.read_text(), HEADER + heading + CHANGES + "\n" + HISTORY)

	def test_package_ships_the_release_version_and_matching_lock(self) -> None:
		project = self.repo / "hillclimb"
		for name in ("pyproject.toml", "uv.lock"):
			_ = shutil.copyfile(ROOT / "hillclimb" / name, project / name)
		version = "1.2.3rc1"
		_ = subprocess.run(["uv", "version", "--no-sync", version], cwd=project, capture_output=True, check=True)
		for name in ("LICENSE", "docs/example", "skills/example"):
			path = self.repo / name
			path.parent.mkdir(exist_ok=True)
			path.touch()
		_ = self.changelog.write_text(HEADER + CHANGES)
		self.git("add", ".")
		self.git("commit", "-qm", "Prepare distribution")

		result = self.prepare()
		self.assertEqual(result.returncode, 0, result.stderr)
		self.assertEqual((self.repo / "env").read_text(), f"VERSION={version}\nPRERELEASE=true\n")
		_ = subprocess.run(
			["bash", SCRIPT.with_name("package-release.sh")],
			cwd=self.repo,
			env={**os.environ, "VERSION": version},
			capture_output=True,
			check=True,
		)
		self.git("diff", "--exit-code", "HEAD^", f"v{version}", "--", ":!CHANGELOG.md")
		with ZipFile(self.repo / f"hillclimb-{version}.zip") as archive:
			archive.extractall(self.repo / "unpacked")
		shipped = self.repo / "unpacked" / f"hillclimb-{version}" / "hillclimb"
		for name in ("pyproject.toml", "uv.lock"):
			self.assertEqual((shipped / name).read_bytes(), (project / name).read_bytes())
		_ = subprocess.run(["uv", "lock", "--check"], cwd=shipped, capture_output=True, check=True)

	def test_rejects_existing_tag_before_writing(self) -> None:
		self.git("tag", "v1.2.3")
		_ = self.changelog.write_text(HEADER + CHANGES)
		result = self.prepare()
		self.assertNotEqual(result.returncode, 0)
		self.assertIn("already been released", result.stderr)
		self.assertEqual(self.changelog.read_text(), HEADER + CHANGES)
		self.assertFalse(self.notes.exists())
		self.assertFalse((self.repo / "env").exists())

	def test_rejects_missing_notes_before_writing(self) -> None:
		for changelog in (HEADER + HISTORY, HISTORY):
			with self.subTest(changelog=changelog):
				_ = self.changelog.write_text(changelog)
				result = self.prepare()
				self.assertNotEqual(result.returncode, 0)
				self.assertIn("nonempty", result.stderr)
				self.assertEqual(self.changelog.read_text(), changelog)
				self.assertFalse(self.notes.exists())
				self.assertFalse((self.repo / "env").exists())
