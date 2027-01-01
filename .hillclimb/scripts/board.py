"""Summarize issue and batch statuses and list active batches by owner."""

import argparse
import re
from collections import Counter, defaultdict
from urllib.parse import quote

from documents import Document, check_fields, discover, read_document
from templates import ROOT, Template, load_templates

BOARD = ROOT / "board/BOARD.md"
COLLECTIONS = {"issue": "Issues", "batch": "Batches"}


def batch_id(doc: Document) -> int:
	return int(doc.path.stem.partition("-")[0])


def status_of(doc: Document) -> str:
	if "Status" not in doc.metadata:
		raise ValueError(f"{doc.path.name}: the board requires Status metadata")
	return doc.metadata["Status"].text


def summary(label: str, template: Template, records: list[Document]) -> str:
	counts = Counter(status_of(doc) for doc in records)
	choices = next((field.choices for field in template.metadata if field.name == "Status"), None)
	statuses = choices or sorted(counts)
	return f"**{label}:** " + " - ".join(f"{counts[status]} {status}" for status in statuses)


def render_board(templates: dict[str, Template], records: dict[str, list[Document]], *, optional: bool) -> bytes | None:
	"""Standalone work can omit the board until a batch needs coordination."""
	groups: dict[str, list[str]] = defaultdict(list)
	for doc in sorted(records["batch"], key=batch_id):
		status = status_of(doc)
		if status not in {"open", "blocked"}:
			continue
		owner = doc.metadata.get("Responsible")
		name = " ".join(owner.text.split()) if owner else ""
		title = re.sub(r"([\\\[\]])", r"\\\1", " ".join(doc.title.split()))
		link = quote(doc.path.relative_to(BOARD.parent, walk_up=True).as_posix())
		marker = " **Blocked**" if status == "blocked" else ""
		groups[name].append(f"- [{batch_id(doc):04d} - {title}]({link}){marker}")

	if optional and not groups:
		return None
	blocks = ["# Board"]
	for key, label in COLLECTIONS.items():
		if key in templates:
			blocks.append(summary(label, templates[key], records[key]))
	blocks.append("## Available")
	if available := groups.pop("", None):
		blocks.append("\n".join(available))
	blocks.append("## Assigned")
	for owner in sorted(groups, key=str.casefold):
		blocks.extend([f"### {owner}", "\n".join(groups[owner])])
	return ("\n\n".join(blocks) + "\n").encode("utf-8")


def generate(*, if_needed: bool = False) -> None:
	templates = load_templates()
	if "batch" not in templates:
		if if_needed:
			return
		raise ValueError("the board requires a batch template")
	collection, errors = discover(templates, set())
	records: dict[str, list[Document]] = {key: [] for key in COLLECTIONS}
	for path, key in collection.items():
		if key not in records:
			continue
		template = templates[key]
		doc = read_document(path, template)
		check_fields(doc, template, collection)
		errors.extend(doc.errors)
		records[key].append(doc)
	if errors:
		raise ValueError("\n".join(errors))

	if BOARD.is_symlink():
		raise ValueError(f"refusing to overwrite a symbolic link: {BOARD}")
	data = render_board(templates, records, optional=if_needed and not BOARD.exists())
	if data is None or (BOARD.exists() and BOARD.read_bytes() == data):
		return
	BOARD.parent.mkdir(parents=True, exist_ok=True)
	_ = BOARD.write_bytes(data)


class Arguments(argparse.Namespace):
	if_needed: bool = False


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	_ = parser.add_argument("--if-needed", action="store_true", help="leave an optional board absent")
	args = parser.parse_args(namespace=Arguments())
	try:
		generate(if_needed=args.if_needed)
		if BOARD.exists():
			print(f"Board: {BOARD}")
	except (OSError, ValueError) as exc:
		parser.error(str(exc))


if __name__ == "__main__":
	main()
