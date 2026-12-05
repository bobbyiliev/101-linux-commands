"""Load the ebook chapters and read the parts the CLI uses."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional

from l101.categories import category_for

TITLE_NAMES = re.compile(r"`([^`]+)`")
OPTION_TOKEN = re.compile(r"`([^`]+)`")
EXAMPLE_HEADING = re.compile(r"^###\s+(?:\d+\.\s*)?(.+)$")


@dataclass
class Option:
    flags: List[str]
    long_flags: List[str]
    description: str
    takes_value: bool = False

    @property
    def label(self) -> str:
        return ", ".join(self.flags + self.long_flags)


@dataclass
class Example:
    title: str
    command: str


@dataclass
class Chapter:
    slug: str
    path: Path
    title: str
    names: List[str]
    summary: str
    summary_markdown: str
    markdown: str
    sections: Dict[str, str] = field(default_factory=dict)
    options: List[Option] = field(default_factory=list)
    examples: List[Example] = field(default_factory=list)

    @property
    def name(self) -> str:
        return self.names[0] if self.names else self.slug

    @property
    def display_name(self) -> str:
        return ", ".join(self.names) if self.names else self.slug

    @property
    def category(self) -> str:
        return category_for(self.slug)

    def find_option(self, flag: str) -> Optional[Option]:
        for option in self.options:
            if flag in option.flags or flag in option.long_flags:
                return option
        return None


def content_dir() -> Path:
    """Find the chapters: an override, the copy inside the package, or the repo."""
    override = os.environ.get("L101_CONTENT_DIR")
    if override:
        return Path(override)

    bundled = Path(__file__).parent / "chapters"
    if bundled.is_dir():
        return bundled

    return Path(__file__).resolve().parents[3] / "ebook" / "en" / "content"


def slug_from_filename(filename: str) -> str:
    stem = Path(filename).stem
    stem = re.sub(r"^\d+-", "", stem)
    stem = re.sub(r"^the-", "", stem)
    return re.sub(r"-commands?$", "", stem)


def split_sections(markdown: str) -> Dict[str, str]:
    sections: Dict[str, str] = {}
    current = None
    lines: List[str] = []
    in_code = False

    for line in markdown.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(lines).strip()
            current = line[3:].strip().rstrip(":")
            lines = []
        elif current is not None:
            lines.append(line)

    if current is not None:
        sections[current] = "\n".join(lines).strip()
    return sections


def first_paragraph(markdown: str) -> str:
    """The first block of plain text after the title."""
    paragraph: List[str] = []
    in_code = False

    for line in markdown.splitlines()[1:]:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            if paragraph:
                break
            continue
        if in_code:
            continue
        if not stripped:
            if paragraph:
                break
            continue
        if stripped.startswith(("#", "|", "-", "*", ">", "<", "!")) or stripped[0].isdigit():
            if paragraph:
                break
            continue
        paragraph.append(stripped)

    return " ".join(paragraph)


def parse_options(section: str) -> List[Option]:
    options: List[Option] = []

    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 2 or set(cells[0]) <= set(":- "):
            continue
        if cells[0].strip("*").lower() in ("option", "short flag", "flag", "options"):
            continue

        short_cell, long_cell = cells[0], cells[1] if len(cells) >= 3 else ""
        description = cells[-1]
        short_tokens = [t.strip() for t in OPTION_TOKEN.findall(short_cell) if t.strip()]
        long_tokens = [t.strip() for t in OPTION_TOKEN.findall(long_cell) if t.strip()]
        flags = [token.split()[0] for token in short_tokens]
        long_flags = [token.split()[0].split("=")[0] for token in long_tokens]
        if not flags and not long_flags:
            continue
        # `-f FILE` or `--file=FILE` means the option is followed by a value
        takes_value = any(" " in t for t in short_tokens) or any(
            " " in t or "=" in t for t in long_tokens
        )
        options.append(Option(flags, long_flags, strip_markdown(description), takes_value))

    return options


def parse_examples(section: str) -> List[Example]:
    examples: List[Example] = []
    title = None
    command_lines: List[str] = []
    in_code = False
    code_is_command = False

    for line in section.splitlines():
        if line.startswith("```"):
            if not in_code:
                in_code = True
                code_is_command = line.strip() in ("```", "```bash", "```sh", "```shell")
                command_lines = []
            else:
                in_code = False
                if title and code_is_command and command_lines:
                    examples.append(Example(title, "\n".join(command_lines).strip()))
                    title = None
            continue
        if in_code:
            command_lines.append(line)
            continue
        match = EXAMPLE_HEADING.match(line)
        if match:
            title = strip_markdown(match.group(1))

    return examples


def strip_markdown(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("`", "").replace("**", "").replace("<br>", " ").strip()


def parse_chapter(path: Path) -> Chapter:
    markdown = path.read_text(encoding="utf-8")
    lines = markdown.splitlines()
    title = lines[0].lstrip("#").strip() if lines else path.stem
    slug = slug_from_filename(path.name)

    names: List[str] = []
    for token in TITLE_NAMES.findall(title):
        names.extend(part.strip() for part in token.split("/") if part.strip())
    if not names:
        names = [slug]

    sections = split_sections(markdown)
    options_section = next(
        (
            body
            for heading, body in sections.items()
            if "option" in heading.lower() or "flag" in heading.lower()
        ),
        "",
    )
    examples_section = next(
        (body for heading, body in sections.items() if "example" in heading.lower()),
        "",
    )

    return Chapter(
        slug=slug,
        path=path,
        title=strip_markdown(title),
        names=names,
        summary=strip_markdown(first_paragraph(markdown)),
        summary_markdown=first_paragraph(markdown),
        markdown=markdown,
        sections=sections,
        options=parse_options(options_section),
        examples=parse_examples(examples_section),
    )


@lru_cache(maxsize=None)
def load_book(directory: Optional[str] = None) -> List[Chapter]:
    root = Path(directory) if directory else content_dir()
    chapters = []
    for path in sorted(root.glob("*.md")):
        if not re.match(r"^\d+-the-", path.name) or path.name.startswith("000-"):
            continue
        chapters.append(parse_chapter(path))
    return chapters


def find_chapter(query: str, chapters: Optional[List[Chapter]] = None) -> Optional[Chapter]:
    """Find a chapter by command name, for example 'ls', 'tac' or 'top-htop'."""
    chapters = chapters if chapters is not None else load_book()
    query = query.strip().lower()

    for chapter in chapters:
        if query in (name.lower() for name in chapter.names) or query == chapter.slug:
            return chapter
    return None


def search(query: str, chapters: Optional[List[Chapter]] = None) -> List[Chapter]:
    """Chapters that match the query, best matches first."""
    chapters = chapters if chapters is not None else load_book()
    words = query.lower().split()
    if not words:
        return []

    scored = []
    for chapter in chapters:
        names = " ".join(chapter.names).lower()
        summary = chapter.summary.lower()
        body = chapter.markdown.lower()
        score = 0
        for word in words:
            if word in (name.lower() for name in chapter.names):
                score += 100
            elif word in names:
                score += 40
            if word in summary:
                score += 10
            if word in body:
                score += 1
            else:
                score = 0
                break
        if score:
            scored.append((score, chapter))

    scored.sort(key=lambda pair: (-pair[0], pair[1].name))
    return [chapter for _, chapter in scored]
