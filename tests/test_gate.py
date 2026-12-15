"""Exercise an installed gate without fetching or writing to the development repository."""

import shutil
import subprocess
import sys
import unittest
from functools import cached_property
from pathlib import Path
from tempfile import TemporaryDirectory
from textwrap import dedent

SOURCE = Path(__file__).resolve().parents[1] / "hillclimb"


class GateTests(unittest.TestCase):
	@cached_property
	def root(self) -> Path:
		root = Path(self.enterContext(TemporaryDirectory()))
		_ = shutil.copytree(
			SOURCE, root / ".hillclimb", ignore=shutil.ignore_patterns("__pycache__", ".venv", ".ruff_cache")
		)
		_ = (root / ".gitignore").write_text("__pycache__/\n")
		return root

	@property
	def gate(self) -> Path:
		return self.root / ".hillclimb/scripts/gate.py"

	def git(self, *args: str) -> str:
		return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

	def commit(self, message: str) -> str:
		_ = self.git("add", ".")
		_ = self.git("commit", "-qm", message)
		return self.git("rev-parse", "HEAD")

	def repository(self) -> str:
		_ = self.git("init", "-q", "-b", "trunk")
		_ = self.git("config", "user.name", "Test")
		_ = self.git("config", "user.email", "test@example.invalid")
		_ = self.git("config", "commit.gpgsign", "false")
		base = self.commit("Install Hillclimb")
		_ = self.git("update-ref", "refs/remotes/origin/trunk", base)
		_ = self.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
		_ = self.git("switch", "-qc", "candidate")
		return base

	def run_gate(self, *args: str, fails: bool = False) -> str:
		result = subprocess.run(
			[sys.executable, self.gate, *args],
			cwd=self.root.parent,
			stdout=subprocess.PIPE,
			stderr=subprocess.STDOUT,
			text=True,
			check=False,
		)
		self.assertNotIn("Traceback", result.stdout)
		self.assertEqual(result.returncode != 0, fails, result.stdout)
		return result.stdout

	def test_default_gate_runs_document_validation(self) -> None:
		project = self.root / ".hillclimb/research/PROJECT.md"
		project.parent.mkdir()
		_ = project.write_text("# Test\n\n## Purpose\nVerify a candidate.\n\n## Boundaries\nOnly test files.\n")
		base = self.repository()
		output = self.run_gate()
		self.assertIn("trunk", output)
		self.assertIn(base, output)
		self.assertIn("documents: 1", output)
		_ = project.write_text("# Test\n")
		output = self.run_gate(fails=True)
		self.assertIn("Purpose", output)
		self.assertIn("uncommitted", output)
		self.assertEqual(self.git("rev-parse", "HEAD"), base)

	def test_context_prefers_remote_baseline_and_supports_detached_head(self) -> None:
		_ = self.gate.write_text(
			dedent(
				"""\
				from checks import run

				def verify(gate):
					context = gate.context
					print(context.source, context.target, context.candidate_commit, context.target_commit)
					gate.require("Repository", (context.repository / ".git").is_dir())

				run(verify)
				"""
			)
		)
		base = self.repository()
		_ = (self.root / "work.txt").write_text("new work")
		candidate = self.commit("Candidate")
		_ = self.git("branch", "batch", candidate)
		_ = self.git("update-ref", "refs/remotes/origin/batch", base)
		self.assertIn(f"candidate batch {candidate} {base}", self.run_gate("--target", "batch"))
		self.assertIn(f"candidate HEAD {candidate} {candidate}", self.run_gate("--target", "HEAD"))
		_ = self.git("switch", "-q", "--detach")
		self.assertIn(f"HEAD trunk {candidate} {base}", self.run_gate())
		self.assertEqual(self.git("status", "--porcelain"), "")

	def test_git_settings_choose_the_remote_baseline_without_fetching(self) -> None:
		_ = self.gate.write_text(
			dedent(
				"""\
				from checks import run

				def verify(gate):
					context = gate.context
					print(context.remote, context.target, context.target_commit)

				run(verify)
				"""
			)
		)
		base = self.repository()
		config = self.root / ".hillclimb/config.toml"
		_ = config.write_text('[git]\nremote = "upstream"\n')
		upstream = self.commit("Track upstream")
		_ = self.git("update-ref", "refs/remotes/upstream/trunk", upstream)
		_ = self.git("symbolic-ref", "refs/remotes/upstream/HEAD", "refs/remotes/upstream/trunk")
		_ = self.git("update-ref", "refs/remotes/upstream/release/v1", base)
		output = self.run_gate()
		self.assertIn(f"upstream trunk {upstream}", output)
		self.assertIn(".hillclimb/config.toml", self.run_gate("--target", "release/v1"))
		_ = config.write_text('[git]\nremote = "upstream"\ntarget = "release/v1"\n')
		self.assertIn(f"upstream release/v1 {base}", self.run_gate())
		self.assertIn(f"upstream trunk {upstream}", self.run_gate("--target", "trunk"))
		self.assertIn(f"upstream HEAD {upstream}", self.run_gate("--target", "HEAD"))
		_ = self.git("branch", "release/v1", upstream)
		_ = self.git("update-ref", "-d", "refs/remotes/upstream/release/v1")
		self.assertIn("release/v1", self.run_gate(fails=True))

	def test_missing_target_stops_before_checks(self) -> None:
		_ = self.gate.write_text("from checks import run\nrun(lambda gate: print('started checks'))\n")
		_ = self.repository()
		output = self.run_gate("--target", "absent", fails=True)
		self.assertIn("absent", output)
		self.assertNotIn("started checks", output)
		_ = self.git("symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
		self.assertIn("--target", self.run_gate(fails=True))
		self.assertIn("started checks", self.run_gate("--target", "trunk"))

	def test_failures_do_not_hide_later_results(self) -> None:
		_ = self.gate.write_text(
			dedent(
				"""\
				import sys
				from checks import run

				def verify(gate):
					gate.check("Failing command", [sys.executable, "-c", "raise SystemExit(7)"])
					gate.require("Performance", 45 < 30)
					gate.check("Unavailable", ["./missing-executable"])
					gate.check("Independent", [sys.executable, "-c", "print('last check ran')"])

				run(verify)
				"""
			)
		)
		_ = self.repository()
		output = self.run_gate(fails=True)
		for message in ("Failing command", "exit 7", "Performance", "Unavailable", "last check ran", "3 failed"):
			self.assertIn(message, output)
		self.assertEqual(self.git("status", "--porcelain"), "")

	def test_review_notice_includes_committed_and_pending_verifier_changes(self) -> None:
		_ = self.gate.write_text(
			dedent(
				"""\
				from checks import run
				run(lambda gate: gate.require("Example", True), review_paths=("tests", "policy.toml"))
				"""
			)
		)
		_ = self.repository()
		self.assertNotIn("Review verification changes", self.run_gate())
		_ = self.gate.write_text(self.gate.read_text() + "# Revised policy\n")
		_ = self.commit("Change gate")
		_ = (self.root / "policy.toml").write_text("private = 42")
		_ = self.git("add", "policy.toml")
		(self.root / ".hillclimb/templates/project.yaml").unlink()
		(self.root / ".hillclimb/uv.lock").unlink()
		_ = (self.root / ".hillclimb/pyproject.toml").write_text("[project]\n")
		(self.root / "tests").mkdir()
		_ = (self.root / "tests/new check.py").write_text("pass")
		_ = (self.root / "tests-unrelated").touch()
		_ = (self.root / "policy.toml.old").touch()
		output = self.run_gate()
		for path in (
			".hillclimb/scripts/gate.py",
			".hillclimb/templates/project.yaml",
			".hillclimb/pyproject.toml",
			".hillclimb/uv.lock",
			"policy.toml",
			"tests/new check.py",
		):
			self.assertIn(path, output)
		self.assertLess(output.index("Review verification changes"), output.index("PASS Example"))
		self.assertNotIn("private = 42", output)
		self.assertNotIn("tests-unrelated", output)
		self.assertNotIn("policy.toml.old", output)
