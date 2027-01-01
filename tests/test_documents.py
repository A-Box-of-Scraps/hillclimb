"""Exercise the CLI in disposable consumer repositories, outside the script directory."""

import shutil
import subprocess
import sys
import unittest
from functools import cached_property
from pathlib import Path
from tempfile import TemporaryDirectory
from textwrap import dedent
from typing import override

SOURCE = Path(__file__).resolve().parents[1] / "hillclimb"

PROJECT = """# Test project

## Purpose
Demonstrate the workflow.

## Boundaries
Only temporary files.
"""

ISSUE = """# Recover offline drafts

- Status: open

## Problem
Restarts lose drafts.

## Goal
Recover the original text.

## Acceptance criteria
- Offline restart restores every character.

## Verification
Restart offline and compare the text.

## References
Discussion with the project owner.
"""

DECISION = """# Store drafts locally

- Date: 2026-03-16
- Decided by: Project owner

## Context
Drafts must survive restarts.

## Decision
Store drafts locally.

## Rationale
Remote storage is unavailable offline.

## Consequences
Storage needs a migration strategy.

## References
Project owner discussion.
"""


class WorkspaceTests(unittest.TestCase):
	@cached_property
	def root(self) -> Path:
		workspace = self.enterContext(TemporaryDirectory())
		root = shutil.copytree(
			SOURCE, Path(workspace) / ".hillclimb", ignore=shutil.ignore_patterns("__pycache__", ".venv", ".ruff_cache")
		)
		(root / "research").mkdir()
		_ = (root / "research/PROJECT.md").write_text(PROJECT, encoding="utf-8")
		return root

	def write(self, name: str, text: str) -> Path:
		path = self.root / name
		path.parent.mkdir(parents=True, exist_ok=True)
		_ = path.write_text(text, encoding="utf-8")
		return path

	def cli(self, script: str, *args: str | Path, fails: bool = False) -> str:
		result = subprocess.run(
			[sys.executable, self.root / "scripts" / script, *args],
			cwd=self.root.parent,
			text=True,
			capture_output=True,
			check=False,
		)
		output = result.stdout + result.stderr
		self.assertNotIn("Traceback", output)
		self.assertEqual(result.returncode != 0, fails, output)
		return output


class DocumentTests(WorkspaceTests):
	def test_strict_template_errors(self) -> None:
		cases = [
			("name: [", "test.yaml"),
			("name: Test\nname: Again\npath: test.md", "duplicate key"),
			("name: Test\npath: test.md\nrequierd: true", "requierd"),
			('name: Test\npath: test.md\nrequired: "true"', "required"),
			("name: Test\npath: test.md\nsections: [{name: A}, {name: A}]", "duplicate field"),
			("name: Test\npath: test.md\nmetadata: [{name: S, choices: [open], default: other}]", "default"),
			("name: Test\npath: test.md\nsections: [{name: A, required_when: {S: [open]}}]", "required_when"),
			("name: Test\npath: test.md\nsections: [{name: A, links: {template: unknown}}]", "unknown template"),
		]
		for text, expected in cases:
			with self.subTest(text=text):
				_ = self.write("templates/test.yaml", text)
				result = self.cli("validate.py", fails=True)
				self.assertIn("test.yaml", result)
				self.assertIn(expected, result)

	def test_new_template_drives_both_commands(self) -> None:
		_ = self.write(
			"templates/benchmark.yaml",
			dedent(
				"""\
				name: Benchmark
				path: benchmarks/*.md
				naming: slug
				metadata:
				  - name: Kind
				    default: quick
				    choices: [quick, extended]
				sections:
				  - name: Result
				    required_when: {Kind: [quick]}
				"""
			),
		)
		_ = self.cli("new.py", "benchmark", "Cold start")
		path = self.root / "benchmarks/cold-start.md"
		self.assertEqual(path.read_text(), "# Cold start\n\n- Kind: quick\n\n## Result\n")
		self.assertIn("Result", self.cli("validate.py", fails=True))
		_ = path.write_text(path.read_text() + "24 ms\n")
		_ = self.cli("validate.py")

	def test_document_lifecycle(self) -> None:
		_ = self.write("board/issues/0001-first.md", ISSUE)
		_ = self.write("board/issues/0005-fifth.md", ISSUE)
		path = self.root / "board/issues/0006-recover-offline-drafts.md"
		self.assertIn(path.name, self.cli("new.py", "issue", "Recover offline drafts"))
		self.assertEqual(
			path.read_text(),
			dedent(
				"""\
				# Recover offline drafts

				- Status: open

				## Problem

				## Goal

				## Acceptance criteria

				## Verification

				## References
				"""
			),
		)
		self.assertIn("Verification", self.cli("validate.py", fails=True))
		_ = path.write_text(ISSUE + "\n## Custom heading\nExtra context.\n")
		_ = self.cli("validate.py")
		_ = path.write_text(ISSUE.replace("open", "resolved"))
		self.assertIn("Resolution", self.cli("validate.py", fails=True))
		_ = path.write_text(path.read_text() + "\n## Resolution\nVerified after restart.\n")
		_ = self.cli("validate.py")
		template = self.root / "templates/issue.yaml"
		_ = template.write_text(template.read_text() + "\n  - name: Evidence\n    required: true\n")
		self.assertIn("Evidence", self.cli("validate.py", fails=True))
		_ = self.cli("new.py", "issue", "Another")
		self.assertIn("## Evidence", (path.parent / "0007-another.md").read_text())

	def test_destinations_and_no_overwrite(self) -> None:
		_ = self.cli("new.py", "project", "Replacement", fails=True)
		self.assertEqual((self.root / "research/PROJECT.md").read_text(), PROJECT)
		_ = self.cli("new.py", "architecture")
		self.assertIn("# Architecture", (self.root / "arch/ARCH.md").read_text())
		_ = self.cli("new.py", "research", "Local DB", "--directory", "storage", "--filename", "sqlite.md")
		self.assertIn("# Local DB", (self.root / "research/notes/storage/sqlite.md").read_text())
		_ = self.cli("new.py", "research", "Escape", "--directory", "../outside", fails=True)
		_ = self.cli("new.py", "issue", "Escape", "--filename", "../0001-escape.md", fails=True)
		_ = self.cli("new.py", "issue", "Test", "--directory", "extra", fails=True)
		self.assertFalse((self.root / "research/outside").exists())
		self.assertFalse((self.root / "board/0001-escape.md").exists())

	def test_filename_validation_and_id_overrides(self) -> None:
		_ = self.write("board/issues/0001-original.md", ISSUE)
		_ = self.cli("new.py", "issue", "Duplicate", "--filename", "0001-other.md", fails=True)
		_ = self.write("board/issues/2-next.md", ISSUE)
		_ = self.write("research/notes/Upper Case.md", "# Topic")
		output = self.cli("validate.py", fails=True)
		self.assertIn("zero-padded ID", output)
		self.assertIn("kebab-case", output)

	def test_discovery_and_targeted_validation(self) -> None:
		_ = self.write("research/notes/plain.md", "# Incomplete")
		_ = self.write("research/notes/group/nested.md", "# Incomplete")
		_ = self.write("arch/custom.md", "# Unmanaged")
		output = self.cli("validate.py", fails=True)
		self.assertIn("plain.md", output)
		self.assertIn("nested.md", output)
		self.assertNotIn("custom.md", output)
		project = self.root / "research/PROJECT.md"
		_ = self.cli("validate.py", project)
		project.unlink()
		self.assertIn("missing required document", self.cli("validate.py", fails=True))
		_ = self.write("templates/other.yaml", "name: Other\npath: research/notes/*.md\n")
		self.assertIn("multiple templates", self.cli("validate.py", fails=True))

	def test_markdown_boundaries_and_read_only_checks(self) -> None:
		path = self.write("board/issues/0001-test.md", ISSUE)
		for replacement in [
			"## verification",
			"### Verification",
			"~~~markdown\n## Verification\n~~~",
			"> ## Verification",
			"## Verification\n\n<!-- comment -->\n\n### Heading\n\n## Extra",
		]:
			with self.subTest(replacement=replacement):
				text = ISSUE.replace("## Verification", replacement)
				_ = path.write_text(text)
				self.assertIn("Verification", self.cli("validate.py", path, fails=True))
				self.assertEqual(path.read_text(), text)
		_ = self.write("research/PROJECT.md", "# Test\n\n## Boundaries\nWIP\n\n## Purpose\n\n~~~\nx\n~~~\n")
		_ = path.write_text(ISSUE.replace("Restart offline and compare the text.", "- WIP"))
		_ = self.cli("validate.py")

	def test_heading_in_bullet_is_not_metadata(self) -> None:
		text = ISSUE.replace("- Status: open", "- # Status: open")
		path = self.write("board/issues/0001-test.md", text)
		self.assertIn("missing required field: Status", self.cli("validate.py", path, fails=True))

	def test_metadata_and_duplicate_fields(self) -> None:
		text = ISSUE.replace("- Status: open", "- Status: open\n- Status: invalid")
		_ = self.write("board/issues/0001-test.md", text + "\n## Goal\nExtra goal.\n")
		result = self.cli("validate.py", fails=True)
		self.assertIn("duplicate metadata", result)
		self.assertIn("duplicate section", result)
		self.assertIn("expected one of", result)

	def test_accepted_batch_and_issue_links(self) -> None:
		_ = self.write("board/issues/0001-test.md", ISSUE)
		batch = ISSUE.replace("## Problem", "## Context\nDiscussion\n\n## Baseline").replace("## Goal", "## Target")
		batch += "\n## Issues\n[Related](../../research/PROJECT.md)\n"
		path = self.write("board/batches/0001-test.md", batch)
		self.assertIn("1 issue link", self.cli("validate.py", fails=True))
		batch = batch.replace("../../research/PROJECT.md", "../issues/0001-test.md")
		_ = path.write_text(batch)
		_ = self.cli("board.py")
		_ = self.cli("validate.py")
		batch = batch.replace("open", "accepted\n- Accepted on: 2026-02-29")
		_ = path.write_text(batch)
		result = self.cli("validate.py", fails=True)
		for key in ["Accepted by", "Accepted on", "Responsible", "Resolution", "Retrospective"]:
			self.assertIn(key, result)
		batch = batch.replace("2026-02-29", "2026-03-01\n- Responsible: Sam\n- Accepted by: Sam")
		_ = path.write_text(batch + "\n## Resolution\nVerified\n\n## Retrospective\nNo changes needed.\n")
		_ = self.cli("board.py")
		_ = self.cli("validate.py")

	def test_ids_and_local_links(self) -> None:
		_ = self.write("board/issues/0001-first.md", ISSUE)
		duplicate = self.write("board/issues/0001-second.md", ISSUE)
		self.assertIn("duplicate ID", self.cli("validate.py", duplicate, fails=True))
		duplicate.unlink()
		_ = self.write(
			"board/issues/0002-second.md",
			ISSUE
			+ dedent(
				"""
				[remote](https://example.invalid)
				[anchor](#goal)
				[local](../../../with%20space.txt#anchor)
				![image](missing.png)
				"""
			),
		)
		result = self.cli("validate.py", fails=True)
		self.assertIn("with%20space.txt", result)
		self.assertIn("missing.png", result)
		(self.root.parent / "with space.txt").touch()
		(self.root / "board/issues/missing.png").touch()
		_ = self.cli("validate.py")

	def test_reciprocal_decision_links(self) -> None:
		old = self.write("decisions/0001-old.md", DECISION)
		new = self.write(
			"decisions/0002-new.md", DECISION.replace("owner\n", "owner\n- Supersedes: [old](0001-old.md)\n")
		)
		result = self.cli("validate.py", new, fails=True)
		self.assertIn(old.name, result)
		self.assertIn(new.name, result)
		self.assertIn("Superseded by", result)
		_ = old.write_text(DECISION.replace("owner\n", "owner\n- Superseded by: [new](0002-new.md)\n"))
		_ = self.cli("validate.py")
		_ = new.write_text(DECISION)
		self.assertIn("Supersedes", self.cli("validate.py", fails=True))


class BoardTests(WorkspaceTests):
	@override
	def setUp(self) -> None:
		_ = self.write("board/issues/0001-test.md", ISSUE)

	def batch(self, number: int, title: str, status: str = "open", owner: str = "") -> Path:
		text = f"# {title}\n\n- Status: {status}\n"
		if owner:
			text += f"- Responsible: {owner}\n"
		if status == "accepted":
			text += "- Accepted by: Sam\n- Accepted on: 2026-03-16\n"
		text += dedent(
			"""
			## Context
			Coordinate recovery work.

			## Baseline
			Drafts disappear.

			## Target
			Drafts survive restarts.

			## Acceptance criteria
			The exact text returns.

			## Verification
			Compare before and after restart.

			## Issues
			- [Test](../issues/0001-test.md)

			## References
			Project discussion.
			"""
		)
		if status in {"accepted", "cancelled"}:
			text += "\n## Resolution\nWork concluded.\n"
		if status == "accepted":
			text += "\n## Retrospective\nNo further changes.\n"
		return self.write(f"board/batches/{number:04d}-batch.md", text)

	def test_board_groups_and_orders_active_batches(self) -> None:
		_ = self.batch(10000, "Last", owner="Zoë")
		_ = self.batch(8, "Interrupted writes", "blocked", "Zoë")
		_ = self.batch(7, "Sync", owner="Ali")
		_ = self.batch(4, "Waiting", "blocked")
		_ = self.batch(3, "Finished", "accepted", "Sam")
		_ = self.batch(2, "Dropped", "cancelled")
		_ = self.batch(1, "Offline drafts")
		_ = self.cli("board.py")
		board = self.root / "board/BOARD.md"
		expected = dedent(
			"""\
			# Board

			**Issues:** 1 open - 0 blocked - 0 resolved - 0 cancelled

			**Batches:** 3 open - 2 blocked - 1 accepted - 1 cancelled

			## Available

			- [0001 - Offline drafts](batches/0001-batch.md)
			- [0004 - Waiting](batches/0004-batch.md) **Blocked**

			## Assigned

			### Ali

			- [0007 - Sync](batches/0007-batch.md)

			### Zoë

			- [0008 - Interrupted writes](batches/0008-batch.md) **Blocked**
			- [10000 - Last](batches/10000-batch.md)
			"""
		)
		self.assertEqual(board.read_bytes(), expected.encode())
		_ = self.cli("board.py")
		self.assertEqual(board.read_bytes(), expected.encode())
		_ = self.cli("validate.py")

	def test_board_freshness_is_read_only(self) -> None:
		board = self.root / "board/BOARD.md"
		_ = self.cli("validate.py")
		self.assertFalse(board.exists())
		_ = self.batch(1, "Drafts")
		self.assertIn("board.py", self.cli("validate.py", fails=True))
		self.assertFalse(board.exists())
		_ = self.cli("board.py")
		initial = board.read_bytes()
		batch = self.batch(1, "Drafts", owner="Sam")
		source = batch.read_bytes()
		_ = self.cli("validate.py", self.root / "board/issues/0001-test.md")
		self.assertIn("BOARD.md", self.cli("validate.py", fails=True))
		self.assertIn("outdated", self.cli("validate.py", board, fails=True))
		self.assertEqual(board.read_bytes(), initial)
		_ = self.cli("board.py")
		self.assertEqual(batch.read_bytes(), source)
		self.assertIn("### Sam", board.read_text())
		_ = self.cli("validate.py")
		_ = self.batch(1, "Drafts", "cancelled", "Sam")
		self.assertIn("board.py", self.cli("validate.py", fails=True))
		_ = self.cli("board.py")
		self.assertIn("**Batches:** 0 open - 0 blocked - 0 accepted - 1 cancelled", board.read_text())
		self.assertTrue(board.read_text().endswith("## Available\n\n## Assigned\n"))
		_ = self.cli("validate.py")

	def test_issue_counts_without_active_batches(self) -> None:
		board = self.root / "board/BOARD.md"
		_ = self.cli("board.py", "--if-needed")
		self.assertFalse(board.exists())
		_ = self.cli("board.py")
		self.assertIn("**Issues:** 1 open - 0 blocked - 0 resolved - 0 cancelled", board.read_text())
		self.assertIn("**Batches:** 0 open - 0 blocked - 0 accepted - 0 cancelled", board.read_text())
		self.assertNotIn("Recover offline drafts", board.read_text())
		_ = self.write("board/issues/0001-test.md", ISSUE.replace("Status: open", "Status: blocked"))
		self.assertIn("outdated", self.cli("validate.py", board, fails=True))
		self.assertIn("outdated", self.cli("validate.py", fails=True))
		_ = self.cli("board.py", "--if-needed")
		self.assertIn("**Issues:** 0 open - 1 blocked - 0 resolved - 0 cancelled", board.read_text())
		_ = self.cli("validate.py")

	def test_counts_follow_template_choices(self) -> None:
		template = self.root / "templates/issue.yaml"
		_ = template.write_text(template.read_text().replace("[open, blocked,", "[blocked, deferred, open,"))
		_ = self.write("board/issues/0002-test.md", ISSUE.replace("Status: open", "Status: deferred"))
		_ = self.cli("board.py")
		board = self.root / "board/BOARD.md"
		self.assertIn("**Issues:** 0 blocked - 1 deferred - 1 open - 0 resolved - 0 cancelled", board.read_text())
		_ = self.cli("validate.py", board)

	def test_invalid_issue_preserves_last_good_board(self) -> None:
		_ = self.cli("board.py")
		board = self.root / "board/BOARD.md"
		original = board.read_bytes()
		_ = self.write("board/issues/0001-test.md", ISSUE.replace("Status: open", "Status: bogus"))
		self.assertIn("Status", self.cli("board.py", fails=True))
		self.assertEqual(board.read_bytes(), original)

	def test_manual_board_changes_require_regeneration(self) -> None:
		_ = self.batch(1, "Edit [drafts]")
		_ = self.cli("board.py")
		board = self.root / "board/BOARD.md"
		original = board.read_bytes()
		self.assertIn(r"[0001 - Edit \[drafts\]](batches/0001-batch.md)", board.read_text())
		_ = board.write_text("# Manual board\n")
		self.assertIn("board.py", self.cli("validate.py", board, fails=True))
		self.assertEqual(board.read_text(), "# Manual board\n")
		_ = self.cli("board.py")
		self.assertEqual(board.read_bytes(), original)

	def test_invalid_batch_preserves_last_good_board(self) -> None:
		_ = self.batch(1, "Drafts")
		_ = self.cli("board.py")
		board = self.root / "board/BOARD.md"
		original = board.read_bytes()
		_ = self.batch(1, "Drafts", "unknown")
		self.assertIn("Status", self.cli("board.py", fails=True))
		self.assertEqual(board.read_bytes(), original)
