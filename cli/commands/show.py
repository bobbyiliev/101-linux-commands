import typer

from commands.command_index import load_command_map
from states.global_state import debug, verbose_flag


COMMANDS = load_command_map()


def show(
    command: str = typer.Argument(..., help="Linux command to show details for"),
) -> None:
    """
    Display description, usage, examples, and notes for a given Linux command.
    """

    key = command.strip().lower()
    info = COMMANDS.get(key)

    if not info:
        typer.secho(
            f"Unknown command '{command}'. Try one of: {', '.join(sorted(COMMANDS))}",
            err=True,
            fg=typer.colors.RED,
        )
        raise typer.Exit(code=1)

    if verbose_flag["enabled"]:
        debug(f"Showing details for command: {key}")

    typer.secho(f"\nCommand: {key}\n", fg=typer.colors.CYAN, bold=True)

    typer.secho("Description:", fg=typer.colors.MAGENTA, bold=True)
    typer.echo(f"  {info['description']}\n")

    typer.secho("Usage:", fg=typer.colors.MAGENTA, bold=True)
    typer.echo(f"  {info['usage']}\n")

    typer.secho("Example:", fg=typer.colors.MAGENTA, bold=True)
    typer.echo(f"  {info['example']}\n")

    typer.secho("Notes:", fg=typer.colors.MAGENTA, bold=True)
    typer.echo(f"{info['notes']}\n")

    if info.get("source"):
        typer.secho("Source:", fg=typer.colors.MAGENTA, bold=True)
        typer.echo(f"  {info['source']}\n")
