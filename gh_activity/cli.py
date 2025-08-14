from __future__ import annotations
import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from .api import list_user_events
from .formatters import summarize_event

app = typer.Typer(no_args_is_help=True)
console = Console()

@app.command()
def activity(
    username: str = typer.Argument(..., help="GitHub username"),
    limit: int = typer.Option(30, "--limit", "-n", help="Max events to show(<= 100)"),
    page: int = typer.Option(1, "--page", "-p", help="Page number for pagination"),
):
    # Show recent GitHub activity for a user
    limit = max(1, min(limit, 100))
    events = list_user_events(username, per_page=limit, page=page)

    if not events:
        console.print(Panel.fit(f"No recent public events for [bold]{username}[/]"))
        raise typer.Exit()

    console.print(Panel.fit(f"[bold]GitHub activity for[/] {username}"))
    for ev in events:
        console.print(" - ", summarize_event(ev))

if __name__ == "__main__":
    app()