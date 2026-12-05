"""Checks against the real chapters in ebook/en/content."""

from pathlib import Path

import pytest

from l101 import book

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
