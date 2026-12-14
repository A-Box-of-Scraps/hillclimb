# /// script
# requires-python = ">=3.15"
# dependencies = ["filelock>=4.5"]
# ///

"""Fast-forward an existing branch on origin to a verified commit.

Configure lock_timeout_seconds, retry_delays_seconds and retry_jitter in the
optional [land] table of .hillclimb/config.toml. Each delay permits one retry
after a competing advance. Use [] to disable retries and 0 to disable jitter.
"""

import argparse
import os
import random
import subprocess
import time
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from checks import REPOSITORY, default_branch, git
from config import LandConfig, load_land_config
from filelock import FileLock, Timeout


@dataclass(frozen=True)
class Candidate:
	branch: str
	commit: str

	@classmethod
	def current(cls) -> Candidate:
		return cls(git("branch", "--show-current"), git("rev-parse", "--verify", "HEAD"))

	def check(self) -> None:
		if self != Candidate.current():
			raise ValueError("HEAD or source branch changed during integration; inspect the worktree and retry")
		if git("status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"):
			raise ValueError("working tree is not clean; commit or set aside changes before landing")
		git_dir = Path(git("rev-parse", "--absolute-git-dir"))
		for state in ("rebase-merge", "rebase-apply", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "sequencer"):
			if (git_dir / state).exists():
				raise ValueError(f"unfinished Git operation ({state}); finish or abort it before landing")


def remote_tip(target: str) -> str:
	result = git("ls-remote", "--refs", "origin", f"refs/heads/{target}")
	if not result:
		raise ValueError(f"origin/{target} does not exist")
	return result.split()[0]


def fetch(target: str) -> str:
	tracking = f"refs/remotes/origin/{target}"
	_ = git("fetch", "--no-tags", "--no-recurse-submodules", "--refmap=", "origin", f"refs/heads/{target}:{tracking}")
	return git("rev-parse", "--verify", tracking)


def common_base(first: str, second: str) -> str:
	base = git("--no-replace-objects", "merge-base", first, second, optional=True)
	if not base:
		raise ValueError("no common ancestor; check the target and make sure the history is complete")
	return base


def inspect(candidate: Candidate, target: str) -> None:
	tip = remote_tip(target)
	print(f"Source: {candidate.branch or 'HEAD'} {candidate.commit}")
	print(f"Target: origin/{target} {tip}")
	print("Dry run: no rebase, gate or push", flush=True)
	candidate.check()
	print("Working tree: clean")
	if not git("--no-lazy-fetch", "rev-parse", "--quiet", "--verify", f"{tip}^{{commit}}", optional=True):
		print("Ancestry unknown: fetch the remote tip and retry")
		return
	base = common_base(candidate.commit, tip)
	if base == candidate.commit:
		print("Already integrated")
	elif base == tip:
		print("Ready for verification; no rebase required")
	else:
		print("Rebase required")


def rebase(candidate: Candidate, target: str, baseline: str) -> Candidate:
	if candidate.branch == target:
		raise ValueError("refusing to rebase the local target branch; use a separate working branch")
	print(f"Rebasing onto origin/{target} ({baseline})", flush=True)
	result = subprocess.run(
		[
			"git",
			"-c",
			"rerere.enabled=false",
			"rebase",
			"--no-autostash",
			"--no-update-refs",
			"--no-autosquash",
			"--no-fork-point",
			"--rebase-merges",
			baseline,
		],
		cwd=REPOSITORY,
		check=False,
	)
	if result.returncode:
		raise ValueError("rebase failed; resolve conflicts and continue or abort the rebase before retrying")
	rebased = Candidate.current()
	if rebased.branch != candidate.branch or common_base(rebased.commit, baseline) != baseline:
		raise ValueError("rebase did not produce the expected branch and ancestry")
	return rebased


def verify(candidate: Candidate, target: str) -> None:
	candidate.check()
	gate = REPOSITORY / ".hillclimb/scripts/gate.py"
	result = subprocess.run(["uv", "run", str(gate), "--target", target], cwd=REPOSITORY, check=False)
	if result.returncode:
		raise ValueError(f"gate failed (exit {result.returncode}); not pushing")
	candidate.check()


def push(candidate: Candidate, target: str, baseline: str) -> bool:
	# Enforce fast-forward ancestry locally. An exact lease also rejects a ref
	# deleted, rewound or advanced to an intermediate commit during the gate.
	if common_base(candidate.commit, baseline) != baseline:
		raise ValueError("refusing a non-fast-forward push")
	ref = f"refs/heads/{target}"
	result = subprocess.run(
		[
			"git",
			"push",
			"--porcelain",
			"--no-follow-tags",
			"--no-recurse-submodules",
			f"--force-with-lease={ref}:{baseline}",
			"origin",
			f"{candidate.commit}:{ref}",
		],
		cwd=REPOSITORY,
		env={**os.environ, "LC_ALL": "C"},
		text=True,
		capture_output=True,
		check=False,
	)
	if result.returncode == 0:
		print(f"Landed {candidate.commit} on origin/{target}")
		return True

	# A transport failure or a policy rejection is not evidence of a race.
	if "(stale info)" in result.stdout or "(failed to update ref)" in result.stdout:
		current = fetch(target)
		if current != baseline and common_base(current, baseline) == baseline:
			return False
	raise ValueError(f"push failed: {result.stderr.strip()}\n{result.stdout.strip()}")


def land(candidate: Candidate, target: str, config: LandConfig) -> None:
	common_dir = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir"))
	key = sha256(target.encode()).hexdigest()
	lock = FileLock(common_dir / f"hillclimb-{key}.lock", timeout=config.lock_timeout_seconds, fallback_to_soft=False)
	delays = config.retry_delays_seconds
	for attempt in range(len(delays) + 1):
		with lock:
			candidate.check()
			baseline = fetch(target)
			candidate.check()
			base = common_base(candidate.commit, baseline)
			if base == candidate.commit:
				print(f"Already integrated into origin/{target}")
				return
			if base != baseline:
				candidate = rebase(candidate, target, baseline)
			verify(candidate, target)
			if push(candidate, target, baseline):
				return

		if attempt == len(delays):
			raise ValueError(f"origin/{target} kept advancing; retry limit reached")
		delay = delays[attempt] * random.uniform(1 - config.retry_jitter, 1 + config.retry_jitter)
		print(f"origin/{target} advanced; retrying in {delay:.1f}s", flush=True)
		time.sleep(delay)


class Arguments(argparse.Namespace):
	target: str | None = None
	dry_run: bool = False


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	_ = parser.add_argument("--target", help="branch name on origin (default: origin/HEAD)")
	_ = parser.add_argument("--dry-run", action="store_true", help="inspect only; do not fetch or integrate")
	args = parser.parse_args(namespace=Arguments())
	try:
		config = load_land_config(REPOSITORY / ".hillclimb/config.toml")
		target = default_branch() if args.target is None else args.target
		if target.startswith(("origin/", "refs/")) or git("check-ref-format", "--branch", target) != target:
			raise ValueError("use a short branch name, not a remote, revision or refspec")
		candidate = Candidate.current()
		if args.dry_run:
			inspect(candidate, target)
		else:
			land(candidate, target, config)
	except Timeout:
		parser.exit(1, "timed out waiting for the target integration lock\n")
	except (ValueError, OSError) as exc:
		parser.exit(1, f"land: {exc}\n")


if __name__ == "__main__":
	main()
