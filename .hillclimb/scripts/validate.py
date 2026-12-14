# /// script
# requires-python = ">=3.15"
# dependencies = ["ruamel.yaml>=0.19.1", "pydantic>=2.14", "markdown-it-py>=4.3"]
# ///

"""Check Hillclimb templates, documents and local references without changing them."""

import argparse
import sys
from collections.abc import Callable
from functools import cache
from pathlib import Path

from documents import Document, check_fields, read_document
from templates import ROOT, Template, load_templates


def check_filenames(template: Template, paths: list[Path], targets: set[Path]) -> list[str]:
	ids: dict[int, Path] = {}
	errors: list[str] = []
	for path in paths:
		relative = path.relative_to(ROOT)
		try:
			number = template.identifier(path)
		except ValueError as exc:
			if not targets or path in targets:
				errors.append(f"{relative}: {exc}")
			continue
		if number is not None:
			previous = ids.setdefault(number, path)
			if previous != path and (not targets or path in targets or previous in targets):
				errors.append(f"{relative}: duplicate ID {number} also in {previous.name}")
	return errors


def discover(templates: dict[str, Template], targets: set[Path]) -> tuple[dict[Path, str], list[str]]:
	collection: dict[Path, str] = {}
	errors: list[str] = []
	for key, template in templates.items():
		paths = sorted(path for path in ROOT.glob(template.path) if path.is_file())
		if not targets and not paths and template.required:
			errors.append(f"{template.path}: missing required document")
		for path in paths:
			relative = path.relative_to(ROOT)
			if path in collection:
				errors.append(f"{relative}: matches multiple templates: {collection[path]}, {key}")
				continue
			collection[path] = key
		errors.extend(check_filenames(template, paths, targets))
	for path in sorted(targets - collection.keys()):
		if not path.is_file():
			errors.append(f"{path}: file not found")
	return collection, errors


def check_supersession(doc: Document, lookup: Callable[[Path], Document | None]) -> None:
	for key, reciprocal in (("Supersedes", "Superseded by"), ("Superseded by", "Supersedes")):
		entry = doc.metadata.get(key)
		if not entry:
			continue
		for path in sorted(entry.links):
			if path == doc.path:
				doc.report("a decision cannot supersede itself", entry.line)
				continue
			other = lookup(path)
			if not other:
				continue
			back = other.metadata.get(reciprocal)
			if not back or doc.path not in back.links:
				doc.report(f"{path.name} needs a reciprocal '{reciprocal}' link to {doc.path.name}", entry.line)


def validate(targets: set[Path]) -> int:
	templates = load_templates()
	collection, errors = discover(templates, targets)
	selected = targets.intersection(collection) if targets else set(collection)

	# Targeted checks also need the far end of each supersession link.
	@cache
	def lookup(path: Path) -> Document | None:
		key = collection.get(path)
		return read_document(path, templates[key]) if key else None

	for path in sorted(selected):
		doc = lookup(path)
		if doc is None:
			continue
		key = collection[path]
		check_fields(doc, templates[key], collection)
		if key == "decision":
			check_supersession(doc, lookup)
		errors.extend(doc.errors)
	for error in errors:
		print(error, file=sys.stderr)
	print(f"Templates: {len(templates)}, documents: {len(selected)}, errors: {len(errors)}.")
	return 1 if errors else 0


class Arguments(argparse.Namespace):
	paths: list[Path] | None = None


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	_ = parser.add_argument("paths", nargs="*", type=Path, help="check only these documents")
	args = parser.parse_args(namespace=Arguments())
	try:
		targets = {path.resolve() for path in args.paths or []}
		sys.exit(validate(targets))
	except (OSError, ValueError) as exc:
		parser.error(str(exc))


if __name__ == "__main__":
	main()
