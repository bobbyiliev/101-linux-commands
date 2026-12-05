from pathlib import Path

import pytest

from l101 import book

FIXTURES = Path(__file__).parent / "fixtures" / "content"


@pytest.fixture(autouse=True)
def fixture_book(monkeypatch):
    """Run every test against the small fixture book."""
    monkeypatch.setenv("L101_CONTENT_DIR", str(FIXTURES))
    monkeypatch.setenv("COLUMNS", "120")
    book.load_book.cache_clear()
    yield
    book.load_book.cache_clear()
