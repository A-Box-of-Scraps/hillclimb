"""Read the structural parts of a Markdown document using CommonMark tokens."""

import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from markdown_it.token import Token
from templates import ROOT, Metadata, Template

MARKDOWN = MarkdownIt()


@dataclass
class Entry:
	line: int
	text: str = ""
	links: set[Path] = field(default_factory=set)


@dataclass
class Document:
	path: Path
	metadata: dict[str, Entry] = field(default_factory=dict)
	sections: dict[str, Entry] = field(default_factory=dict)
	errors: list[str] = field(default_factory=list)

	def report(self, message: str, line: int | None = None) -> None:
		location = str(self.path.relative_to(ROOT))
		if line is not None:
			location += f":{line}"
		self.errors.append(f"{location}: {message}")


def collect_links(doc: Document, entry: Entry, token: Token, line: int) -> None:
	for child in token.children or []:
		if child.type not in {"link_open", "image"}:
			continue
		href = child.attrGet("src" if child.type == "image" else "href")
		if not isinstance(href, str):
			continue
		try:
			url = urlsplit(href)
			if url.scheme or url.netloc or not url.path:
				continue
			path = (doc.path.parent / unquote(url.path)).resolve()
			if not path.exists():
				doc.report(f"broken local link: {href}", line)
			elif child.type == "link_open":
				entry.links.add(path)
		except ValueError, OSError:
			doc.report(f"invalid local link: {href}", line)


def content(token: Token) -> str:
	if token.type in {"fence", "code_block"}:
		return token.content.strip()
	if token.type in {"inline", "html_block"}:
		return re.sub(r"<!--.*?-->", "", token.content, flags=re.DOTALL).strip()
	return ""


def read_document(path: Path, template: Template) -> Document:
	doc = Document(path)
	tokens = MARKDOWN.parse(path.read_text(encoding="utf-8"))
	title = None
	intro = Entry(1)
	section = intro
	section_names = {s.name for s in template.sections}
	metadata_names = {m.name for m in template.metadata}
	top_level_list = False

	for index, token in enumerate(tokens):
		line = token.map[0] + 1 if token.map else 1
		if token.level == 0:
			top_level_list = token.type == "bullet_list_open"
		top_heading = token.type == "heading_open" and token.level == 0
		if top_heading and token.tag == "h1":
			if title is not None:
				doc.report("duplicate title", line)
			title = content(tokens[index + 1])
			continue
		if top_heading and token.tag == "h2":
			heading = content(tokens[index + 1])
			if heading in section_names and heading in doc.sections:
				doc.report(f"duplicate section: {heading}", line)
			section = Entry(line)
			doc.sections[heading] = section
			continue

		# Headings can contain links but do not supply a section's body.
		if token.type == "inline" and tokens[index - 1].type == "heading_open":
			collect_links(doc, section, token, line)
			continue

		# Only the first paragraph of a top-level bullet before the sections
		# can declare metadata. Lists in the body and fenced examples cannot.
		if (
			section is intro
			and top_level_list
			and token.type == "inline"
			and token.level == 3
			and tokens[index - 2].type == "list_item_open"
		):
			name, colon, value = content(token).partition(":")
			if colon and name in doc.metadata:
				doc.report(f"duplicate metadata: {name}", line)
			if colon and name in metadata_names:
				item = Entry(line, value.strip())
				doc.metadata[name] = item
				collect_links(doc, item, token, line)
				continue

		if token.type == "inline":
			collect_links(doc, section, token, line)
		if not section.text:
			section.text = content(token)

	if template.title.required and not title:
		doc.report("missing or empty title")
	if template.introduction.required and not intro.text:
		doc.report("missing or empty introduction")
	return doc


def check_fields(doc: Document, template: Template, collection: dict[Path, str]) -> None:
	values = {name: field.text for name, field in doc.metadata.items()}
	for rule in [*template.metadata, *template.sections]:
		entries = doc.metadata if isinstance(rule, Metadata) else doc.sections
		entry = entries.get(rule.name)
		if entry is None:
			if rule.is_required(values):
				doc.report(f"missing required field: {rule.name}")
			continue
		if not entry.text and rule.is_required(values):
			doc.report(f"empty required field: {rule.name}", entry.line)
			continue
		if isinstance(rule, Metadata) and (error := rule.check_value(entry.text)):
			doc.report(f"{rule.name}: {error}", entry.line)
		if rule.links:
			expected = rule.links.template
			matching = {p for p in entry.links if collection.get(p) == expected}
			if len(matching) < rule.links.minimum:
				doc.report(f"{rule.name}: expected at least {rule.links.minimum} {expected} link(s)", entry.line)
			for other in sorted(entry.links - matching):
				doc.report(f"{rule.name}: {other.name} does not match the {expected} template", entry.line)
