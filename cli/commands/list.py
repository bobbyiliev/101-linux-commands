import typer

from commands.command_index import load_commands
from states.global_state import debug, verbose_flag

app = typer.Typer(help="List common Linux commands with descriptions and examples.")


def _clean_description(description: str) -> str:
    """Keep list output readable when descriptions come from markdown content."""
    description = " ".join(description.split())
    if len(description) <= 100:
        return description
    return f"{description[:97].rstrip()}..."


@app.callback(invoke_without_command=True)
def list_commands(
    limit: int = typer.Option(
        20,
        "--limit",
        "-n",
        min=1,
        help="Maximum number of commands to display.",
    ),
):
    """List available Linux commands with descriptions and examples."""
    commands = load_commands()
    if verbose_flag["enabled"]:
        debug(f"Listing {len(commands)} commands")

    typer.echo("\nAvailable Linux Commands:\n")
    for cmd in commands[:limit]:
        typer.echo(f"{cmd['name']} - {_clean_description(cmd['description'])}")

        if verbose_flag["enabled"]:
            if cmd.get("example"):
                typer.echo(f"  Example: {cmd['example']}")
            if cmd.get("source"):
                typer.echo(f"  Source: {cmd['source']}")
            typer.echo()

    if len(commands) > limit:
        typer.echo(
            f"\nShowing {limit} of {len(commands)} commands. Use --limit to show more."
        )
