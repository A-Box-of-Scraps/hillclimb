"""Run land.py against disposable bare remotes, linked worktrees and independent clones."""

import os
import shutil
import subprocess
import sys
import time
import unittest
from functools import cached_property
from pathlib import Path
from tempfile import TemporaryDirectory
from textwrap import dedent, indent
from typing import override
from unittest.mock import patch

from hillclimb.scripts.config import LandConfig, load_config

SOURCE = Path(__file__).resolve().parents[1] / "hillclimb"

BOARD = ".hillclimb/board/BOARD.md"

RECORD = """\
import subprocess
import sys
from pathlib import Path
from checks import inspect_candidate

assert sys.argv[1] == "--target"
context = inspect_candidate(sys.argv[2])
assert not context.dirty
trial = Path.cwd().parent
with (trial / "calls").open("a") as log:
	print(context.source, context.target, context.candidate_commit, context.target_commit, file=log)
"""

ADVANCE = """\
other = trial / "other"
subprocess.run(["git", "commit", "-qm", "Concurrent change", "--allow-empty"], cwd=other, check=True)
subprocess.run(["git", "push", "-q", "origin", "HEAD:trunk"], cwd=other, check=True)
"""


def git(repo: Path, *args: str) -> str:
	return subprocess.check_output(["git", *args], cwd=repo, text=True, stderr=subprocess.STDOUT).strip()


def commit(repo: Path, name: str, text: str) -> str:
	_ = (repo / name).write_text(text)
	_ = git(repo, "add", ".")
	_ = git(repo, "commit", "-qm", name)
	return git(repo, "rev-parse", "HEAD")


class LandConfigTests(unittest.TestCase):
	def test_missing_and_partial_config_keep_defaults(self) -> None:
		with TemporaryDirectory() as root:
			path = Path(root) / "config.toml"
			defaults = LandConfig(600, (1, 3, 10), 0.2)
			self.assertEqual(load_config(path).land, defaults)
			for content in ("", "[land]"):
				_ = path.write_text(content)
				self.assertEqual(load_config(path).land, defaults)
			_ = path.write_text("[land]\nretry_jitter = 1")
			self.assertEqual(load_config(path).land, LandConfig(600, (1, 3, 10), 1))


class LandingTests(unittest.TestCase):
	@cached_property
	def root(self) -> Path:
		return Path(self.enterContext(TemporaryDirectory()))

	@property
	def repo(self) -> Path:
		return self.root / "work"

	@property
	def remote(self) -> Path:
		return self.root / "origin.git"

	@property
	def calls(self) -> list[list[str]]:
		path = self.root / "calls"
		return [line.split() for line in path.read_text().splitlines()] if path.exists() else []

	@override
	def setUp(self) -> None:
		self.enterContext(
			patch.dict(
				os.environ,
				{
					"GIT_CONFIG_GLOBAL": os.devnull,
					"GIT_AUTHOR_NAME": "Test",
					"GIT_COMMITTER_NAME": "Test",
					"GIT_AUTHOR_EMAIL": "test@example.invalid",
					"GIT_COMMITTER_EMAIL": "test@example.invalid",
				},
			)
		)
		_ = git(self.root, "init", "-q", "--bare", "-b", "trunk", "origin.git")
		_ = git(self.root, "init", "-q", "-b", "trunk", "work")
		_ = git(self.repo, "remote", "add", "origin", str(self.remote))
		installation = shutil.copytree(
			SOURCE, self.repo / ".hillclimb", ignore=shutil.ignore_patterns("__pycache__", ".venv", ".ruff_cache")
		)
		(installation / "research").mkdir()
		_ = (installation / "research/PROJECT.md").write_text("# Test project\n")
		_ = (installation / "scripts/gate.py").write_text(RECORD)
		_ = commit(self.repo, "base", "initial")
		_ = git(self.repo, "push", "origin", "trunk", "trunk:batch/drafts")
		_ = git(self.repo, "remote", "set-head", "origin", "trunk")
		_ = git(self.repo, "switch", "-qc", "candidate")

	def land(self, *args: str, fails: bool = False, repo: Path | None = None) -> str:
		scripts = (repo or self.repo) / ".hillclimb/scripts"
		result = subprocess.run(
			[sys.executable, str(scripts / "land.py"), *args],
			cwd=self.root,
			text=True,
			stdout=subprocess.PIPE,
			stderr=subprocess.STDOUT,
			check=False,
			timeout=20,
		)
		self.assertNotIn("Traceback", result.stdout)
		self.assertEqual(result.returncode != 0, fails, result.stdout)
		return result.stdout

	def test_inspection_and_idempotent_landing(self) -> None:
		base = git(self.repo, "rev-parse", "trunk")
		candidate = commit(self.repo, "change", "ready")
		refs = git(self.repo, "show-ref")
		output = self.land("--dry-run")
		for expected in ("origin/trunk", "candidate", base, candidate, "no rebase required"):
			self.assertIn(expected, output)
		self.assertEqual(git(self.repo, "show-ref"), refs)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), base)
		self.assertFalse(self.calls)
		_ = self.land()
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), candidate)
		self.assertEqual(git(self.repo, "rev-parse", "trunk"), base)
		self.assertIn("Already integrated", self.land())
		self.assertEqual(self.calls, [["candidate", "trunk", candidate, base]])

	def test_remote_and_target_apply_to_inspection_gate_and_push(self) -> None:
		origin = git(self.remote, "show-ref")
		upstream = self.root / "upstream.git"
		_ = git(self.root, "clone", "-q", "--bare", str(self.remote), str(upstream))
		_ = git(self.repo, "remote", "add", "upstream", str(upstream))
		baseline = commit(self.repo, "baseline", "upstream only")
		_ = git(self.repo, "push", "-q", "upstream", "HEAD:trunk")
		_ = git(self.repo, "remote", "set-head", "upstream", "trunk")
		path = ".hillclimb/config.toml"
		_ = commit(self.repo, path, '[git]\nremote = "upstream"')
		self.assertIn(f"upstream/trunk {baseline}", self.land("--dry-run"))
		config = '[git]\nremote = "upstream"\ntarget = "batch/drafts"'
		candidate = commit(self.repo, path, config)
		self.assertIn("upstream/batch/drafts", self.land("--dry-run"))
		self.assertIn("upstream/trunk", self.land("--target", "trunk"))
		self.assertEqual(self.calls, [["candidate", "trunk", candidate, baseline]])
		self.assertEqual(git(upstream, "rev-parse", "trunk"), candidate)
		self.assertIn("upstream/batch/drafts", self.land())
		self.assertEqual(git(upstream, "rev-parse", "batch/drafts"), candidate)
		self.assertEqual(git(self.remote, "show-ref"), origin)

	def test_rebase_changing_git_settings_stops_before_verification(self) -> None:
		_ = git(self.root, "clone", "-q", "origin.git", "other")
		other = self.root / "other"
		baseline = commit(other, ".hillclimb/config.toml", '[git]\nremote = "upstream"')
		_ = git(other, "push", "-q", "origin", "trunk")
		_ = commit(self.repo, "work", "candidate")
		self.assertIn("Git settings changed during rebase", self.land(fails=True))
		self.assertFalse(self.calls)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), baseline)

	def test_invalid_config_stops_before_integration(self) -> None:
		base = git(self.remote, "show-ref")
		for settings, expected in (
			("[land", "config.toml"),
			("[lands]", "lands"),
			("git = true", "git"),
			("git.remot = 'upstream'", "git.remot"),
			("git.remote = ''", "git.remote"),
			("git.remote = 'missing'", "missing"),
			("git.remote = '--upload-pack'", "git.remote"),
			(f"git.remote = '{self.remote}'", "git.remote"),
			("git.target = 123", "git.target"),
			("git.target = 'origin/trunk'", "git.target"),
			("git.target = 'refs/heads/trunk'", "git.target"),
			("land.rety_jitter = 1", "land.rety_jitter"),
			("land = false", "land"),
			("land.lock_timeout_seconds = 0", "lock_timeout_seconds"),
			("land.lock_timeout_seconds = true", "lock_timeout_seconds"),
			("land.retry_delays_seconds = 1", "retry_delays_seconds"),
			("land.retry_delays_seconds = [1, -1]", "retry_delays_seconds"),
			("land.retry_delays_seconds = [inf]", "retry_delays_seconds"),
			("land.retry_delays_seconds = [1e99]", "retry_delays_seconds"),
			("land.retry_jitter = nan", "retry_jitter"),
			("land.retry_jitter = 1.1", "retry_jitter"),
		):
			with self.subTest(settings=settings):
				_ = commit(self.repo, ".hillclimb/config.toml", settings)
				output = self.land(fails=True)
				self.assertIn("config.toml", output)
				self.assertIn(expected, output)
		self.assertIn("retry_jitter", self.land("--dry-run", fails=True))
		self.assertEqual(git(self.remote, "show-ref"), base)
		self.assertFalse(self.calls)

	def test_dirty_work_and_invalid_targets_never_run_the_gate(self) -> None:
		base = git(self.remote, "show-ref")
		_ = commit(self.repo, "change", "ready")
		_ = self.land("--target", "missing", fails=True)
		_ = self.land("--target", "trunk:other", fails=True)
		_ = (self.repo / "untracked").touch()
		self.assertIn("not clean", self.land(fails=True))
		(self.repo / "untracked").unlink()
		_ = (self.repo / "change").write_text("dirty")
		self.assertIn("not clean", self.land(fails=True))
		_ = git(self.repo, "add", "change")
		self.assertIn("not clean", self.land(fails=True))
		self.assertEqual(git(self.remote, "show-ref"), base)
		self.assertFalse(self.calls)

	def test_rebase_preserves_individual_commits_and_local_branches(self) -> None:
		_ = git(self.root, "clone", "-q", "origin.git", "other")
		other = self.root / "other"
		tip = commit(other, "remote-change", "concurrent")
		_ = git(other, "push", "origin", "HEAD:batch/drafts")
		_ = commit(self.repo, "first", "one")
		source = commit(self.repo, "second", "two")
		_ = git(self.repo, "branch", "keep", source)
		_ = git(self.repo, "config", "rebase.updateRefs", "true")
		self.assertIn("Ancestry unknown", self.land("--dry-run", "--target", "batch/drafts"))
		_ = self.land("--target", "batch/drafts")
		landed = git(self.remote, "rev-parse", "batch/drafts")
		self.assertEqual(git(self.repo, "rev-parse", "HEAD"), landed)
		self.assertEqual(git(self.repo, "rev-parse", "keep"), source)
		self.assertEqual(git(self.remote, "rev-parse", "batch/drafts~2"), tip)
		self.assertEqual(self.calls, [["candidate", "batch/drafts", landed, tip]])

	def prepare_board(self) -> None:
		(self.repo / ".hillclimb/board/batches").mkdir(parents=True)
		_ = commit(
			self.repo,
			".hillclimb/templates/batch.yaml",
			dedent("""\
				name: Batch
				path: board/batches/*.md
				naming: sequential
				metadata:
				  - name: Status
				    choices: [open, blocked]
				    required: true
				"""),
		)

	def test_refresh_board_before_gate_without_rebase(self) -> None:
		self.prepare_board()
		source = commit(self.repo, ".hillclimb/board/batches/0001-first.md", "# First\n\n- Status: open\n")
		_ = self.land("--dry-run")
		self.assertFalse((self.repo / BOARD).exists())
		_ = self.land()
		tip = git(self.remote, "rev-parse", "trunk")
		self.assertEqual(self.calls[0][2], tip)
		self.assertEqual(git(self.remote, "rev-parse", "trunk^"), source)
		self.assertEqual(git(self.remote, "log", "-1", "--format=%s"), "chore(hillclimb): refresh BOARD.md")
		self.assertEqual(git(self.remote, "diff", "--name-only", source, tip), BOARD)
		self.assertIn("0001 - First", git(self.remote, "show", f"trunk:{BOARD}"))
		unchanged = commit(self.repo, "another", "ready")
		_ = self.land()
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), unchanged)

	def land_parallel_batches(self, local_board: str) -> None:
		self.prepare_board()
		base = commit(self.repo, BOARD, "initial\n")
		_ = git(self.repo, "switch", "-qc", "parallel", base)
		_ = (self.repo / BOARD).write_text("remote\n")
		tip = commit(self.repo, ".hillclimb/board/batches/0001-first.md", "# First\n\n- Status: open\n")
		_ = git(self.repo, "push", "origin", "HEAD:trunk")
		_ = git(self.repo, "switch", "-q", "candidate")
		(self.repo / ".hillclimb/board/batches").mkdir(exist_ok=True)
		_ = (self.repo / BOARD).write_text(local_board)
		_ = commit(self.repo, ".hillclimb/board/batches/0002-second.md", "# Second\n\n- Status: open\n")
		_ = self.land()
		landed = git(self.remote, "rev-parse", "trunk")
		self.assertEqual(self.calls, [["candidate", "trunk", landed, tip]])
		board = git(self.remote, "show", f"trunk:{BOARD}")
		self.assertIn("**Batches:** 2 open - 0 blocked", board)
		self.assertIn("0001 - First", board)
		self.assertIn("0002 - Second", board)
		self.assertFalse(git(self.repo, "status", "--porcelain"))

	def test_board_conflict_does_not_interrupt_rebase(self) -> None:
		self.land_parallel_batches("local\n")

	def test_identical_board_edits_still_require_refresh(self) -> None:
		self.land_parallel_batches("remote\n")

	def test_record_and_board_conflicts_stop_before_gate(self) -> None:
		self.prepare_board()
		path = ".hillclimb/board/batches/0001-first.md"
		_ = (self.repo / BOARD).write_text("initial\n")
		_ = commit(self.repo, path, "# First\n\n- Status: open\n")
		_ = git(self.repo, "switch", "-qc", "parallel")
		_ = (self.repo / BOARD).write_text("remote\n")
		tip = commit(self.repo, path, "# Remote\n\n- Status: open\n")
		_ = git(self.repo, "push", "origin", "HEAD:trunk")
		_ = git(self.repo, "switch", "-q", "candidate")
		_ = (self.repo / BOARD).write_text("local\n")
		_ = commit(self.repo, path, "# Local\n\n- Status: open\n")
		self.assertIn("rebase failed", self.land(fails=True))
		self.assertIn(f"UU {path}", git(self.repo, "status", "--short"))
		self.assertFalse(self.calls)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), tip)
		_ = git(self.repo, "rebase", "--abort")

	def test_invalid_records_stop_refresh_before_gate(self) -> None:
		self.prepare_board()
		_ = commit(self.repo, ".hillclimb/board/batches/0001-test.md", "# Test\n\n- Status: unknown\n")
		self.assertIn("Status", self.land(fails=True))
		self.assertFalse(self.calls)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), git(self.repo, "rev-parse", "trunk"))

	def test_unfinished_merge_cannot_land_even_with_a_clean_tree(self) -> None:
		_ = git(self.repo, "switch", "-qc", "alternate")
		_ = git(self.repo, "commit", "-qm", "Alternate", "--allow-empty")
		_ = git(self.repo, "switch", "-q", "candidate")
		_ = commit(self.repo, "change", "ready")
		_ = git(self.repo, "merge", "--no-ff", "--no-commit", "alternate")
		self.assertFalse(git(self.repo, "status", "--porcelain"))
		self.assertIn("unfinished Git operation", self.land(fails=True))
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), git(self.repo, "rev-parse", "trunk"))
		self.assertFalse(self.calls)

	def test_conflict_requires_manual_resolution(self) -> None:
		_ = git(self.root, "clone", "-q", "origin.git", "other")
		other = self.root / "other"
		tip = commit(other, "base", "remote")
		_ = git(other, "push", "origin", "trunk")
		_ = commit(self.repo, "base", "local")
		self.assertIn("rebase failed", self.land(fails=True))
		self.assertIn("UU base", git(self.repo, "status", "--short"))
		self.assertFalse(self.calls)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), tip)
		_ = git(self.repo, "rebase", "--abort")

	def test_gate_failure_or_mutation_stops_before_push(self) -> None:
		initial = git(self.remote, "show-ref")
		for policy, error in [
			("raise SystemExit(4)", "gate failed"),
			("Path('base').write_text('mutated')", "not clean"),
			("subprocess.run(['git', 'commit', '--allow-empty', '-qm', 'mutation'], check=True)", "HEAD"),
		]:
			with self.subTest(policy=policy):
				_ = commit(self.repo, ".hillclimb/scripts/gate.py", RECORD + policy)
				self.assertIn(error, self.land(fails=True))
				self.assertEqual(git(self.remote, "show-ref"), initial)

	def test_hook_rejection_does_not_retry(self) -> None:
		hook = self.remote / "hooks/pre-receive"
		_ = hook.write_text("#!/bin/sh\nexit 1\n")
		hook.chmod(0o755)
		_ = commit(self.repo, "change", "ready")
		self.assertIn("push failed", self.land(fails=True))
		self.assertEqual(len(self.calls), 1)

	def test_lock_serializes_worktrees_only_for_the_same_target(self) -> None:
		other = self.root / "linked"
		_ = git(self.repo, "worktree", "add", "-qb", "second", str(other), "trunk")
		_ = (other / ".hillclimb/config.toml").write_text("[land]\nlock_timeout_seconds = 0.1")
		second = commit(other, "second", "linked worktree")

		upstream = self.root / "upstream.git"
		third = self.root / "third"
		_ = git(self.root, "clone", "-q", "--bare", str(self.remote), str(upstream))
		_ = git(self.repo, "remote", "add", "upstream", str(upstream))
		_ = git(self.repo, "worktree", "add", "-qb", "third", str(third), "trunk")
		config = '[git]\nremote = "upstream"\ntarget = "trunk"\n[land]\nlock_timeout_seconds = 0.1'
		independent = commit(third, ".hillclimb/config.toml", config)

		wait = dedent(
			"""\
			import time
			if context.source == "candidate":
				(trial / "waiting").touch()
				deadline = time.monotonic() + 15
				while not (trial / "release").exists():
					if time.monotonic() > deadline:
						raise SystemExit("test timed out waiting for release")
					time.sleep(0.02)
			"""
		)
		first = commit(self.repo, ".hillclimb/scripts/gate.py", RECORD + wait)
		with subprocess.Popen(
			[sys.executable, self.repo / ".hillclimb/scripts/land.py"],
			cwd=self.root,
			stdout=subprocess.PIPE,
			stderr=subprocess.STDOUT,
			text=True,
		) as process:
			try:
				deadline = time.monotonic() + 8
				while not (self.root / "waiting").exists():
					self.assertIsNone(process.poll())
					self.assertLess(time.monotonic(), deadline)
					time.sleep(0.02)
				timeout = self.land(repo=other, fails=True)
				self.assertIn("timed out", timeout)
				self.assertEqual(len(self.calls), 1)
				_ = self.land("--target", "batch/drafts", repo=other)
				self.assertEqual(git(self.remote, "rev-parse", "batch/drafts"), second)
				_ = self.land(repo=third)
				self.assertEqual(git(upstream, "rev-parse", "trunk"), independent)
			finally:
				(self.root / "release").touch()
			out, _ = process.communicate(timeout=10)
			self.assertEqual(process.returncode, 0, out)
		_ = self.land(repo=other)
		self.assertEqual(git(self.remote, "rev-parse", "trunk^"), first)
		self.assertEqual(self.calls[-1][2], git(self.remote, "rev-parse", "trunk"))
		self.assertEqual(self.calls[-1][3], first)
		self.assertEqual(git(self.remote, "show", "trunk:second"), "linked worktree")

	def competing_clone(self, *, reject_retry: bool = False) -> str:
		_ = git(self.root, "clone", "-q", "origin.git", "other")
		_ = commit(self.root / "other", "peer", "competing change")
		policy = RECORD + 'if not Path("peer").exists():\n' + indent(ADVANCE, "\t")
		if reject_retry:
			policy += "else:\n\traise SystemExit(5)\n"
		return commit(self.repo, ".hillclimb/scripts/gate.py", policy)

	def test_remote_advance_rebases_and_repeats_the_gate(self) -> None:
		original = self.competing_clone()
		output = self.land()
		self.assertIn("retrying", output)
		other = git(self.root / "other", "rev-parse", "HEAD")
		landed = git(self.remote, "rev-parse", "trunk")
		self.assertEqual(git(self.remote, "rev-parse", "trunk^"), other)
		self.assertEqual(git(self.remote, "show", "trunk:peer"), "competing change")
		self.assertEqual(len(self.calls), 2)
		self.assertEqual(self.calls[0][2], original)
		self.assertEqual(self.calls[1][2:], [landed, other])
		self.assertNotEqual(original, landed)

	def test_failed_reverification_preserves_the_competing_update(self) -> None:
		_ = commit(self.repo, ".hillclimb/config.toml", "[land]\nretry_delays_seconds = [0]")
		_ = self.competing_clone(reject_retry=True)
		output = self.land(fails=True)
		self.assertIn("gate failed", output)
		self.assertEqual(len(self.calls), 2)
		other = git(self.root / "other", "rev-parse", "HEAD")
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), other)
		self.assertEqual(self.calls[1][3], other)

	def test_advance_inside_candidate_history_still_requires_a_new_gate(self) -> None:
		_ = commit(self.repo, ".hillclimb/config.toml", "[land]\nretry_delays_seconds = [0]")
		intermediate = commit(self.repo, "first", "one")
		policy = dedent(
			"""\
			if context.target_commit == subprocess.check_output(["git", "rev-parse", "HEAD^"], text=True).strip():
				raise SystemExit(8)
			subprocess.run(["git", "push", "-q", "origin", "HEAD^:refs/heads/trunk"], check=True)
			"""
		)
		_ = commit(self.repo, ".hillclimb/scripts/gate.py", RECORD + policy)
		self.assertIn("gate failed", self.land(fails=True))
		self.assertEqual(len(self.calls), 2)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), intermediate)

	def test_deleted_target_is_not_recreated(self) -> None:
		policy = 'subprocess.run(["git", "push", "-q", "origin", "--delete", "batch/drafts"], check=True)\n'
		_ = commit(self.repo, ".hillclimb/scripts/gate.py", RECORD + policy)
		_ = self.land("--target", "batch/drafts", fails=True)
		self.assertEqual(len(self.calls), 1)
		self.assertNotIn("refs/heads/batch/drafts", git(self.remote, "show-ref"))

	def test_empty_retry_schedule_preserves_the_competing_update(self) -> None:
		_ = commit(self.repo, ".hillclimb/config.toml", "[land]\nretry_delays_seconds = []")
		_ = self.competing_clone()
		output = self.land(fails=True)
		self.assertIn("retry limit", output)
		self.assertNotIn("retrying", output)
		self.assertEqual(len(self.calls), 1)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), git(self.root / "other", "rev-parse", "HEAD"))

	def test_repeated_races_follow_the_configured_schedule(self) -> None:
		_ = commit(self.repo, ".hillclimb/config.toml", "[land]\nretry_delays_seconds = [0, 0.5]\nretry_jitter = 0")
		_ = git(self.root, "clone", "-q", "origin.git", "other")
		_ = commit(self.repo, ".hillclimb/scripts/gate.py", RECORD + ADVANCE)
		output = self.land(fails=True)
		self.assertIn("retrying in 0.0s", output)
		self.assertIn("retrying in 0.5s", output)
		self.assertIn("retry limit", output)
		self.assertEqual(len(self.calls), 3)
		self.assertEqual(len({call[3] for call in self.calls}), 3)
		self.assertEqual(git(self.remote, "rev-parse", "trunk"), git(self.root / "other", "rev-parse", "HEAD"))
