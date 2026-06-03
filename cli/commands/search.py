from typing import List

import typer

from commands.command_index import CommandInfo, load_commands
from states.global_state import debug, verbose_flag

app = typer.Typer(help=("Search available commands by keyword (name or description)."))


def _search_commands(
    keyword: str,
    commands: List[CommandInfo],
) -> List[CommandInfo]:
    k = (keyword or "").strip().lower()
    if not k:
        return []
    return [
        cmd
        for cmd in commands
        if (k in cmd.get("name", "").lower())
        or (k in cmd.get("description", "").lower())
    ]


@app.callback(invoke_without_command=True)
def search(
    keyword: str = typer.Argument(
        ...,
        help="Keyword to search for, e.g. 'grep'",
    ),
) -> None:
    """
    Search available commands by keyword (matches command name or description).
    Example: python cli.py search grep
    """
    results = _search_commands(keyword, load_commands())
    if not results:
        typer.echo("No commands found.")
        raise typer.Exit(code=1)

    if verbose_flag["enabled"]:
        debug(f"Found {len(results)} commands matching '{keyword}'")

    for cmd in results:
        name = cmd.get("name", "").strip()
        desc = cmd.get("description", "").strip()
        typer.echo(f"{name}: {desc}")
