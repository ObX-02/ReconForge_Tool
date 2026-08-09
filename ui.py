"""
ui.py

Rich terminal interface for ReconForge.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from config import APP_NAME, VERSION

console = Console()


def show_banner():
    """
    Display the application banner.
    """

    console.print(
        Panel.fit(
            f"[bold cyan]{APP_NAME}[/bold cyan]\n"
            f"[green]Version {VERSION}[/green]\n"
            "[white]Passive Reconnaissance Framework[/white]"
        )
    )


def show_summary(summary):
    """
    Display summary information.
    """

    table = Table(title="Recon Summary")

    table.add_column("Item", style="cyan")
    table.add_column("Value", style="green")

    for key, value in summary.items():
        table.add_row(key, str(value))

    console.print(table)


def show_info(message):
    """
    Display an informational message.
    """

    console.print(f"[cyan][*][/cyan] {message}")


def show_success(message):
    """
    Display a success message.
    """

    console.print(f"[green][+][/green] {message}")


def show_error(message):
    """
    Display an error message.
    """

    console.print(f"[red][-][/red] {message}")