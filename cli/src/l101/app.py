"""The `l101` command line tool."""

from __future__ import annotations

import difflib
import os
import random
from datetime import date
from typing import Any, Dict, List, Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.markup import escape
from rich.table import Table
from typer.core import TyperGroup

from l101 import __version__
from l101.book import Chapter, find_chapter, load_book, search
from l101.categories import CATEGORIES, OTHER
from l101.explain import explain_line
from l101.quiz import LETTERS, command_of_the_day, make_questions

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


@app.command(context_settings={"ignore_unknown_options": True, "allow_extra_args": True})
def explain(
    words: List[str] = typer.Argument(
        ..., help="The command line to explain. Put it in quotes if it has a pipe (|)."
    ),
) -> None:
    """Explain each option in a command line, for example: l101 explain "tar -xzvf a.tgz"."""
    segments = explain_line(" ".join(words) if len(words) > 1 else words[0])
    if not segments:
        console.print('Give me a command to explain, for example: l101 explain "ls -la"')
        raise typer.Exit(code=1)

    for number, segment in enumerate(segments):
        if number:
            console.print()
        if segment.chapter:
            console.print(
                f"[bold cyan]{segment.command}[/bold cyan]  {segment.chapter.summary}"
            )
        else:
            console.print(f"[bold cyan]{segment.command}[/bold cyan]")
        for note in segment.notes:
            console.print(f"  {note}")
        if segment.parts:
            table = Table(show_header=False, box=None, padding=(0, 2, 0, 2))
            table.add_column("Part", no_wrap=True)
            table.add_column("Meaning")
            for part in segment.parts:
                style = "bold" if part.known else "bold yellow"
                table.add_row(f"[{style}]{escape(part.text)}[/{style}]", escape(part.meaning))
            console.print(table)

    known = [s.chapter.name for s in segments if s.chapter]
    if known:
        console.print()
        console.print("Read more: " + ", ".join(f"[bold]l101 {name}[/bold]" for name in known))


@app.command()
def quiz(
    questions: int = typer.Option(
        5, "--questions", "-n", min=1, max=50, help="How many questions."
    ),
    category: Optional[str] = typer.Option(
        None, "--category", "-c", help="Only ask about one topic, for example 'text'."
    ),
    seed: Optional[int] = typer.Option(None, "--seed", hidden=True),
) -> None:
    """Test yourself with a few multiple choice questions."""
    rng = random.Random(seed)
    asked = make_questions(load_book(), questions, rng, category)
    if not asked:
        console.print(
            "Not enough commands for a quiz. Try another topic or leave out --category."
        )
        raise typer.Exit(code=1)

    score = 0
    for number, question in enumerate(asked, 1):
        console.print(f"\n[bold]Question {number} of {len(asked)}[/bold]")
        console.print(escape(question.text))
        for letter, choice in zip(LETTERS, question.choices):
            console.print(f"  [bold]{letter}[/bold]) {escape(choice)}")

        answer = typer.prompt("Your answer (A, B, C or D)", default="", show_default=False)
        if answer.strip().upper()[:1] == question.answer_letter:
            score += 1
            console.print("[green]Correct.[/green]")
        else:
            right = f"{question.answer_letter}) {escape(question.choices[question.answer])}"
            console.print(f"[yellow]Not quite.[/yellow] The answer is {right}")
        console.print(f"Read more: [bold]l101 {question.chapter.name}[/bold]")

    console.print(f"\n[bold]You got {score} of {len(asked)} right.[/bold]")


@app.command()
def today(
    pick_random: bool = typer.Option(
        False, "--random", "-r", help="Pick any command instead."
    ),
) -> None:
    """Show the command of the day, with a few examples."""
    chapters = load_book()
    chapter = (
        random.choice(chapters) if pick_random else command_of_the_day(chapters, date.today())
    )

    console.print(f"[bold cyan]{chapter.display_name}[/bold cyan]  {escape(chapter.summary)}")
    one_line = [e for e in chapter.examples if "\n" not in e.command]
    for example in one_line[:3]:
        console.print(f"\n  {escape(example.title)}")
        console.print(f"  [bold]{escape(example.command)}[/bold]")
    console.print(f"\nRead the chapter: [bold]l101 {chapter.name}[/bold]")


def main() -> None:
    app()
