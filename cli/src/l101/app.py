"""The `l101` command line tool."""

from __future__ import annotations

import difflib
import os
from typing import Any, Dict, List, Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table
from typer.core import TyperGroup

from l101 import __version__
from l101.book import Chapter, find_chapter, load_book, search
from l101.categories import CATEGORIES, OTHER

console = Console()


class DefaultToShow(TyperGroup):
    """Let `l101 tar` work the same as `l101 show tar`."""

    def parse_args(self, ctx: Any, args: List[str]) -> List[str]:
        if args and not args[0].startswith("-") and args[0] not in self.commands:
            args = ["show", *args]
        return super().parse_args(ctx, args)


app = typer.Typer(
    cls=DefaultToShow,
    help=(
        "Learn Linux commands from the 101 Linux Commands ebook.\n\n"
        "Examples:\n\n"
        "  l101 tar            read the chapter about tar\n\n"
        "  l101 search disk    find commands about disks\n\n"
        "  l101 list           see all commands by topic"
    ),
    no_args_is_help=True,
    add_completion=False,
    rich_markup_mode=None,
)


def version_callback(value: bool) -> None:
    if value:
        typer.echo(f"l101 {__version__}")
        raise typer.Exit()


@app.callback()
def main_options(
    version: bool = typer.Option(
        False, "--version", callback=version_callback, is_eager=True, help="Show the version."
    ),
) -> None:
    """Learn Linux commands from the 101 Linux Commands ebook."""


def get_chapter_or_exit(name: str) -> Chapter:
    chapter = find_chapter(name)
    if chapter:
        return chapter

    chapters = load_book()
    names = [n for c in chapters for n in c.names]
    suggestions = difflib.get_close_matches(name, names, n=3, cutoff=0.6)
    console.print(f"The book has no chapter about [bold]{name}[/bold].")
    if suggestions:
        console.print("Did you mean: " + ", ".join(f"[bold]{s}[/bold]" for s in suggestions))
    console.print(f"Try [bold]l101 search {name}[/bold] to search all chapters.")
    raise typer.Exit(code=1)


def print_markdown(text: str, use_pager: bool) -> None:
    rendered = Markdown(text, code_theme="ansi_dark")
    if use_pager and console.is_terminal:
        # -R keeps the colors, -F exits when the text fits on one screen
        os.environ.setdefault("LESS", "-RFX")
        with console.pager(styles=True):
            console.print(rendered)
    else:
        console.print(rendered)


@app.command()
def show(
    name: str = typer.Argument(..., help="The command to read about, for example ls."),
    examples: bool = typer.Option(False, "--examples", "-e", help="Show only the examples."),
    options: bool = typer.Option(False, "--options", "-o", help="Show only the options."),
    raw: bool = typer.Option(False, "--raw", help="Print the chapter as plain Markdown."),
    pager: bool = typer.Option(
        True, "--pager/--no-pager", help="Use a pager for long chapters."
    ),
) -> None:
    """Read the chapter about a command."""
    chapter = get_chapter_or_exit(name)

    if examples or options:
        wanted = []
        for heading, body in chapter.sections.items():
            lower = heading.lower()
            if (examples and "example" in lower) or (
                options and ("option" in lower or "flag" in lower)
            ):
                wanted.append(f"## {heading}\n\n{body}")
        if not wanted:
            part = "examples" if examples else "options"
            console.print(f"The {chapter.display_name} chapter has no {part} section.")
            raise typer.Exit(code=1)
        text = f"# {chapter.title}\n\n" + "\n\n".join(wanted)
    else:
        text = chapter.markdown

    if raw:
        typer.echo(text)
    else:
        print_markdown(text, pager)


def chapters_by_topic(category: Optional[str]) -> Dict[str, List[Chapter]]:
    """Chapters grouped by topic, keeping only topics that match `category`."""
    groups: Dict[str, List[Chapter]] = {name: [] for name in [*CATEGORIES, OTHER]}
    for chapter in load_book():
        groups[chapter.category].append(chapter)

    if category:
        groups = {k: v for k, v in groups.items() if category.lower() in k.lower()}
    return {k: sorted(v, key=lambda c: c.name) for k, v in groups.items() if v}


def chapter_table(chapters: List[Chapter], title: Optional[str] = None) -> Table:
    table = Table(title=title, title_justify="left", show_header=False, box=None)
    table.add_column("Command", style="bold cyan", no_wrap=True)
    table.add_column("What it does")
    for chapter in chapters:
        table.add_row(chapter.display_name, chapter.summary)
    return table


@app.command("list")
def list_commands(
    category: Optional[str] = typer.Option(
        None, "--category", "-c", help="Only show one topic, for example 'network'."
    ),
    names_only: bool = typer.Option(False, "--names", help="Print only the command names."),
) -> None:
    """List all commands in the book, grouped by topic."""
    groups = chapters_by_topic(category)

    if not groups:
        console.print(f"No topic matches [bold]{category}[/bold]. Topics:")
        for name in [*CATEGORIES, OTHER]:
            console.print(f"  {name}")
        raise typer.Exit(code=1)

    if names_only:
        for group in groups.values():
            for chapter in group:
                typer.echo(chapter.name)
        return

    for heading, group in groups.items():
        console.print(chapter_table(group, heading))
        console.print()

    console.print(
        "Read a chapter with [bold]l101 NAME[/bold], for example [bold]l101 ls[/bold]."
    )


@app.command("search")
def search_commands(
    words: List[str] = typer.Argument(
        ..., help="What you are looking for, for example 'disk space'."
    ),
) -> None:
    """Find commands by name or by what they do."""
    query = " ".join(words)
    results = search(query)
    if not results:
        console.print(f"Nothing in the book matches [bold]{query}[/bold].")
        raise typer.Exit(code=1)

    table = chapter_table(results[:15])
    console.print(table)
    if len(results) > 15:
        console.print(
            f"Showing 15 of {len(results)} matches. Add more words to narrow it down."
        )


def main() -> None:
    app()
