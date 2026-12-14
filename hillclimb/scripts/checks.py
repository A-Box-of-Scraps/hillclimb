"""Git context and reporting for the project's editable gate."""

import argparse
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Context:
	repository: Path
	source: str
	target: str
	candidate_commit: str
	target_commit: str
	changed_files: frozenset[str]
	dirty: bool


def git(*args: str, optional: bool = False) -> str:
	result = subprocess.run(
		["git", "--no-optional-locks", *args],
		cwd=REPOSITORY,
		capture_output=True,
		text=True,
		errors="surrogateescape",
		check=False,
	)
	if optional and result.returncode == 1:
		return ""
	if result.returncode:
		raise ValueError(result.stderr.strip() or f"git {args[0]} failed")
	return result.stdout.removesuffix("\n")


def default_branch() -> str:
	default = git("symbolic-ref", "--quiet", "refs/remotes/origin/HEAD", optional=True)
	if not default.startswith("refs/remotes/origin/"):
		raise ValueError("no recorded default branch for origin; provide --target <branch>")
	return default.removeprefix("refs/remotes/origin/")


def resolve_target(target: str | None) -> tuple[str, str]:
	if target is None:
		target = default_branch()
		refs = (f"refs/remotes/origin/{target}",)
	elif target == "HEAD" or target.startswith(("refs/", "origin/")):
		refs = (target,)
	else:
		# Prefer the fetched baseline over a stale local branch, without
		# fetching or moving refs during a development check.
		refs = (f"refs/remotes/origin/{target}", f"refs/heads/{target}", target)

	for ref in refs:
		commit = git("rev-parse", "--verify", "--quiet", "--end-of-options", f"{ref}^{{commit}}", optional=True)
		if commit:
			return target, commit
	raise ValueError(f"unknown target {target!r}; fetch the branch or provide an existing --target")


def inspect_candidate(target: str | None) -> Context:
	target, baseline = resolve_target(target)
	source = git("branch", "--show-current") or "HEAD"
	candidate = git("rev-parse", "--verify", "HEAD")
	diff = git("diff", "--name-only", "-z", "--no-renames", baseline, candidate, "--")
	status = git("status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=all")
	# Porcelain v1 prefixes each path with two status columns and a space.
	# Disabling rename detection keeps both the old and new paths visible.
	changed = {path for path in diff.split("\0") if path}
	changed.update(record[3:] for record in status.split("\0") if record)
	return Context(REPOSITORY, source, target, candidate, baseline, frozenset(changed), bool(status))


class Gate:
	def __init__(self, context: Context) -> None:
		self.context: Context = context
		self.passed: int = 0
		self.failed: list[str] = []

	def require(self, name: str, condition: bool, detail: str = "") -> bool:
		"""Record a project-specific condition without skipping independent checks."""
		if condition:
			self.passed += 1
			print(f"PASS {name}", flush=True)
		else:
			self.failed.append(name)
			print(f"FAIL {name}" + (f": {detail}" if detail else ""), flush=True)
		return condition

	def check(self, name: str, command: list[str]) -> bool:
		"""Stream a command's output and return whether dependent work can proceed."""
		print(f"Checking {name}", flush=True)
		try:
			result = subprocess.run(command, cwd=self.context.repository, check=False)
		except OSError as exc:
			return self.require(name, False, str(exc))
		return self.require(name, result.returncode == 0, f"exit {result.returncode}")


def show_context(context: Context, review_paths: tuple[str, ...]) -> None:
	state = " + uncommitted changes" if context.dirty else ""
	print(f"Candidate: {context.source} {context.candidate_commit}{state}")
	print(f"Target:    {context.target} {context.target_commit}")
	watched = (".hillclimb/scripts", ".hillclimb/templates", *review_paths)
	changes = [path for path in context.changed_files if any(Path(path).is_relative_to(root) for root in watched)]
	if changes:
		print("Review verification changes:")
		for path in sorted(changes):
			print(f"  {path}")


class Arguments(argparse.Namespace):
	target: str | None = None


def run(verify: Callable[[Gate], None], *, review_paths: tuple[str, ...] = ()) -> None:
	parser = argparse.ArgumentParser(description="Run the project gate against a locally known Git target.")
	_ = parser.add_argument("--target", help="branch or revision (default: origin/HEAD)")
	args = parser.parse_args(namespace=Arguments())
	try:
		context = inspect_candidate(args.target)
	except (OSError, ValueError) as exc:
		parser.error(str(exc))
	show_context(context, review_paths)
	gate = Gate(context)
	verify(gate)
	failures = f": {', '.join(gate.failed)}" if gate.failed else ""
	print(f"{gate.passed} passed, {len(gate.failed)} failed{failures}")
	if gate.failed:
		raise SystemExit(1)
