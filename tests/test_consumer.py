"""Exercise the distribution as a consumer with Git and uv, not Hillclimb's own setup."""

import os
import shutil
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from textwrap import dedent

DISTRIBUTION = Path(__file__).resolve().parents[1] / "hillclimb"
ISSUE = "hillclimb/issue/0001-complete-the-table"
BATCH = "hillclimb/batch/primes"
PRIMES = "2 3 5 7 11 13 17 19\n"

POLICY = """\
import sys
from checks import run


def verify(gate):
	gate.check("Documents", [sys.executable, ".hillclimb/scripts/validate.py"])
	gate.require("Gate interpreter", sys.prefix == str(gate.context.repository / ".hillclimb/.venv"))
	if (gate.context.repository / "pyproject.toml").exists():
		gate.check("Host Python", ["python", "check_host.py"])
	table = (gate.context.repository / "primes.txt").read_text().split()
	expected = [str(n) for n in range(2, 20) if all(n % d for d in range(2, n))]
	gate.require("Complete prime table", table == expected)


run(verify)
"""


HOST_PROJECT = """\
[project]
name = "prime-table"
version = "1.0"
requires-python = ">=3.12,<3.13"
dependencies = ["mdurl==0.1.2"]

[tool.ruff]
target-version = "py312"
"""

HOST_CHECK = """\
import os
import sys
from pathlib import Path

import mdurl

root = Path(__file__).resolve().parent
print(f"Host: {Path.cwd()} {sys.executable}")
assert Path.cwd() == root
assert Path(sys.prefix) == root / ".venv"
assert sys.version_info[:2] == (3, 12)
assert not os.environ.get("VIRTUAL_ENV") or Path(os.environ["VIRTUAL_ENV"]) == root / ".venv"
assert Path(mdurl.__file__).is_relative_to(root / ".venv")
"""


def command(repo: Path, *args: str, fails: bool = False) -> str:
	env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "MISE_", "PYTHON", "VIRTUAL_ENV"))}
	env.update(
		GIT_CONFIG_GLOBAL=os.devnull,
		GIT_CONFIG_NOSYSTEM="1",
		GIT_AUTHOR_NAME="Fixture owner",
		GIT_AUTHOR_EMAIL="owner@example.invalid",
		GIT_COMMITTER_NAME="Fixture owner",
		GIT_COMMITTER_EMAIL="owner@example.invalid",
		UV_NO_CONFIG="1",
	)
	# Model a caller with the consumer's Python environment active.
	if (repo / ".venv").is_dir():
		env["VIRTUAL_ENV"] = str(repo / ".venv")
		bin_dir = repo / ".venv" / ("Scripts" if os.name == "nt" else "bin")
		env["PATH"] = str(bin_dir) + os.pathsep + env["PATH"]
	result = subprocess.run(
		args, cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120, check=False
	)
	if (result.returncode != 0) != fails:
		raise AssertionError(f"{args} returned {result.returncode}:\n{result.stdout}")
	return result.stdout.strip()


def hillclimb(repo: Path, script: str, *args: str, fails: bool = False) -> str:
	return command(
		repo, "uv", "run", "--project", ".hillclimb", "--locked", f".hillclimb/scripts/{script}.py", *args, fails=fails
	)


def commit(repo: Path, message: str) -> str:
	_ = command(repo, "git", "add", ".")
	_ = command(repo, "git", "commit", "-qm", message)
	return command(repo, "git", "rev-parse", "HEAD")


def fill(path: Path, **sections: str) -> None:
	text = path.read_text()
	for heading, body in sections.items():
		name = heading.replace("_", " ")
		text = text.replace(f"## {name}\n", f"## {name}\n{body}\n")
	_ = path.write_text(text)


def plan(repo: Path) -> None:
	root = repo / ".hillclimb"
	_ = (repo / "primes.txt").write_text("2 3 5 7\n")
	_ = hillclimb(repo, "new", "project", "Prime table")
	fill(root / "research/PROJECT.md", Purpose="Publish a reference table.", Boundaries="Integers below 20.")
	_ = hillclimb(repo, "new", "issue", "Complete the table")
	fill(
		root / "board/issues/0001-complete-the-table.md",
		Problem="The table ends at seven.",
		Goal="List all primes below 20.",
		Acceptance_criteria="Include each prime once in ascending order.",
		Verification="Compare the table with trial division.",
		References="[Current table](../../../primes.txt)",
	)
	_ = hillclimb(repo, "new", "batch", "Publish primes")
	fill(
		root / "board/batches/0001-publish-primes.md",
		Context="Prepare a reference table for publication.",
		Baseline="Four primes.",
		Target="Eight primes.",
		Acceptance_criteria="The published table is complete.",
		Verification="Check the delivered file in a fresh clone.",
		Issues="[Complete the table](../issues/0001-complete-the-table.md)",
		References="[Project](../../research/PROJECT.md)",
	)
	_ = hillclimb(repo, "board")
	_ = hillclimb(repo, "validate")


class ConsumerTests(unittest.TestCase):
	def repository(self) -> Path:
		workspace = Path(self.enterContext(TemporaryDirectory())).resolve()
		_ = command(workspace, "git", "init", "-q", "--bare", "-b", "trunk", "origin.git")
		_ = command(workspace, "git", "init", "-q", "-b", "trunk", "work")
		repo = workspace / "work"
		_ = command(repo, "git", "remote", "add", "origin", "../origin.git")
		return repo

	def test_fresh_installation(self) -> None:
		repo = self.repository()
		self.install(repo)
		self.deliver(repo)
		self.assertFalse((repo / ".venv").exists())
		self.assertFalse((repo / "uv.lock").exists())

	def test_python_312_consumer(self) -> None:
		repo = self.repository()
		_ = (repo / "pyproject.toml").write_text(HOST_PROJECT)
		_ = (repo / ".python-version").write_text("3.12\n")
		_ = (repo / "check_host.py").write_text(HOST_CHECK)
		_ = command(repo, "uv", "sync")
		lock = (repo / "uv.lock").read_bytes()
		marker = repo / ".venv/marker"
		marker.touch()
		self.install(repo)
		probe = repo / "probe.py"
		_ = probe.write_text("try:\n    pass\nexcept ValueError, OSError:\n    pass\n")
		self.assertIn("3.12", command(repo, "ruff", "check", "probe.py", fails=True))
		probe.unlink()
		self.deliver(repo)
		self.assertEqual((repo / "pyproject.toml").read_text(), HOST_PROJECT)
		self.assertEqual((repo / "uv.lock").read_bytes(), lock)
		self.assertTrue(marker.exists())

	def install(self, repo: Path) -> None:
		_ = shutil.copytree(
			DISTRIBUTION, repo / ".hillclimb", ignore=shutil.ignore_patterns("__pycache__", ".venv", ".ruff_cache")
		)
		_ = commit(repo, "Install Hillclimb")
		for attempt in range(2):
			with self.subTest(sync=attempt + 1):
				_ = command(repo, "uv", "sync", "--project", ".hillclimb", "--locked")
				self.assertTrue((repo / ".hillclimb/.venv/pyvenv.cfg").is_file())
				self.assertEqual(command(repo, "git", "status", "--porcelain"), "")
		_ = command(repo, "basedpyright", "--project", ".hillclimb")
		_ = command(repo, "ruff", "check", ".hillclimb/scripts")
		plan(repo)
		self.assertIn("PASS Hillclimb documents", hillclimb(repo, "gate", "--target", "HEAD"))
		_ = (repo / ".hillclimb/scripts/gate.py").write_text(POLICY)

	def deliver(self, repo: Path) -> None:
		remote = repo.parent / "origin.git"
		base = commit(repo, "Plan the publication")
		_ = command(repo, "git", "push", "-q", "origin", "trunk", f"trunk:{BATCH}")
		_ = command(repo, "git", "remote", "set-head", "origin", "--auto")
		_ = command(repo, "git", "switch", "-qc", ISSUE)
		root = repo / ".hillclimb/board"
		issue = root / "issues/0001-complete-the-table.md"
		_ = issue.write_text(
			issue.read_text().replace("Status: open", "Status: resolved")
			+ "\n## Resolution\nExtended the table. Check it with the gate.\n"
		)
		_ = (repo / "primes.txt").write_text("2 3 5 7 11 13 17\n")
		_ = commit(repo, "Try an incomplete result")
		rejection = hillclimb(repo, "land", "--target", BATCH, fails=True)
		self.assertIn("PASS Documents", rejection)
		self.assertIn("PASS Gate interpreter", rejection)
		if (repo / "pyproject.toml").exists():
			self.assertIn(f"Host: {repo} {repo / '.venv'}", rejection)
			self.assertIn("PASS Host Python", rejection)
		self.assertIn("FAIL Complete prime table", rejection)
		self.assertEqual(command(remote, "git", "rev-parse", BATCH), base)

		_ = (repo / "primes.txt").write_text(PRIMES)
		_ = command(repo, "git", "commit", "-qam", "Complete the table", "--amend")
		issue_tip = command(repo, "git", "rev-parse", "HEAD")
		landed = hillclimb(repo, "land", "--target", BATCH)
		self.assertIn(f"Candidate: {ISSUE} {issue_tip}\n", landed)
		self.assertRegex(landed, rf"Target:\s+{BATCH} {base}\n")
		self.assertEqual(command(remote, "git", "rev-parse", BATCH), issue_tip)
		self.assertEqual(command(remote, "git", "rev-parse", "trunk"), base)

		_ = command(repo, "git", "switch", "-qc", BATCH, f"origin/{BATCH}")
		batch = root / "batches/0001-publish-primes.md"
		accepted = dedent(
			"""\
			- Status: accepted
			- Responsible: Fixture owner
			- Accepted by: Fixture owner
			- Accepted on: 2026-12-14
			"""
		)
		_ = batch.write_text(
			batch.read_text().replace("- Status: open\n", accepted)
			+ "\n## Resolution\nVerified eight primes.\n\n## Retrospective\nCheck the upper boundary.\n"
		)
		self.assertIn("outdated", hillclimb(repo, "validate", fails=True))
		_ = hillclimb(repo, "board")
		tip = commit(repo, "Accept the publication")
		published = hillclimb(repo, "land")
		self.assertIn(f"Candidate: {BATCH} {tip}\n", published)
		self.assertRegex(published, rf"Target:\s+trunk {base}\n")
		self.assertEqual(command(repo, "git", "status", "--porcelain"), "")

		delivered = repo.parent / "delivered"
		_ = command(repo.parent, "git", "clone", "-q", str(remote), str(delivered))
		self.assertEqual(command(delivered, "git", "rev-parse", "HEAD"), tip)
		self.assertEqual((delivered / "primes.txt").read_text(), PRIMES)
		self.assertNotIn("Publish primes", (delivered / ".hillclimb/board/BOARD.md").read_text())
		if (delivered / "pyproject.toml").exists():
			_ = command(delivered, "uv", "sync", "--locked")
		self.assertIn("PASS Complete prime table", hillclimb(delivered, "gate"))
		self.assertEqual(command(delivered, "git", "status", "--porcelain"), "")
