"""Checks against the real chapters in ebook/en/content."""

import re
from pathlib import Path

import pytest

from l101 import book
from l101.categories import OTHER

CONTENT = Path(__file__).resolve().parents[2] / "ebook" / "en" / "content"


@pytest.fixture
def chapters(monkeypatch):
    monkeypatch.setenv("L101_CONTENT_DIR", str(CONTENT))
    book.load_book.cache_clear()
    return book.load_book()


def test_every_chapter_loads(chapters):
    assert len(chapters) > 100
    for chapter in chapters:
        assert chapter.names, chapter.path.name
        assert chapter.summary, chapter.path.name


def test_command_names_are_unique(chapters):
    names = [name for chapter in chapters for name in chapter.names]
    duplicates = sorted({name for name in names if names.count(name) > 1})

    assert duplicates == []


SECTIONS = [
    "What it does",
    "Syntax",
    "Common options",
    "Examples",
    "Tips and common mistakes",
    "Try it yourself",
    "Going further",
    "Related commands",
]


def test_chapters_follow_the_guidelines(chapters):
    """See Guidelines.md for the chapter structure."""
    problems = []
    for chapter in chapters:
        name = chapter.path.name
        title = chapter.markdown.splitlines()[0]
        if not re.match(r"^# The `[^`]+`( and `[^`]+`)? commands?$", title):
            problems.append(f"{name}: the title must look like: # The `name` command")

        headings = list(chapter.sections)
        unknown = [h for h in headings if h not in SECTIONS]
        if unknown:
            problems.append(
                f"{name}: unknown sections {unknown}, use the names in Guidelines.md"
            )
        elif headings != [s for s in SECTIONS if s in headings]:
            problems.append(f"{name}: sections are not in the order of Guidelines.md")
        for required in ("What it does", "Examples", "Related commands"):
            if required not in headings:
                problems.append(f"{name}: missing the '{required}' section")
        if "Common options" in headings and not chapter.options:
            problems.append(f"{name}: the Common options table could not be read")
        if "—" in chapter.markdown or "–" in chapter.markdown:
            problems.append(
                f"{name}: use a comma, a period or parentheses instead of a long dash"
            )

    assert problems == []


def test_every_chapter_has_a_topic(chapters):
    """New chapters need a topic in cli/src/l101/categories.py."""
    missing = [c.path.name for c in chapters if c.category == OTHER]

    assert missing == []
