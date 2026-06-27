import sys
from io import StringIO

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from sentinel.models.ip_report import IPReport


def _pick_box() -> box.Box:
    encoding = sys.stdout.encoding or ""
    if encoding.upper() in ("UTF-8", "UTF8"):
        return box.SIMPLE
    return box.ASCII


def _format_key(key: str) -> str:
    return key.replace("_", " ").title()


def _render_source_table(console: Console, source) -> None:
    table = Table(
        title=source.source_name.upper(),
        box=_pick_box(),
        show_header=False,
        title_style="bold",
    )
    table.add_column("Field", style="dim", width=22)
    table.add_column("Value")

    if source.status == "skipped":
        table.add_row("Status", "[dim]skipped[/dim]")
        if source.error:
            table.add_row("Reason", f"[dim]{source.error}[/dim]")
    elif source.status == "error":
        table.add_row("Status", "[red]error[/red]")
        table.add_row("Error", f"[red]{source.error}[/red]")
    else:
        table.add_row("Status", "[green]ok[/green]")
        for key, value in source.data.items():
            display_key = _format_key(key)
            display_value = str(value) if value is not None else "N/A"
            table.add_row(display_key, display_value)

    console.print(table)


def _render_sources(console: Console, report: IPReport) -> None:
    console.print("[bold]Threat Intelligence[/bold]")
    console.print()

    if not report.sources:
        console.print("  No threat intelligence sources configured.")
        console.print("  Set API keys via environment variables.")
        return

    for src in report.sources:
        _render_source_table(console, src)
        console.print()


def _risk_style(level: str) -> str:
    return {
        "critical": "bold red",
        "high": "red",
        "medium": "yellow",
        "low": "green",
    }.get(level, "dim")


def render(report: IPReport, no_color: bool = False) -> str:
    buf = StringIO()
    safe_box = _pick_box()
    console = Console(file=buf, width=80, no_color=no_color, highlight=False, safe_box=True)

    target_info = (
        f"IP:          {report.ip}\n"
        f"Reverse DNS: {report.rdns or 'N/A'}\n"
        f"Private:     {'Yes' if report.is_private else 'No'}"
    )
    console.print(Panel(target_info, title="Target Information", border_style="blue", box=safe_box))
    console.print()

    _render_sources(console, report)

    risk_text = (
        f"Score: {report.risk_score}/100\n"
        f"Level: [{_risk_style(report.risk_level)}]{report.risk_level}[/{_risk_style(report.risk_level)}]"
    )
    console.print(Panel(risk_text, title="Risk Assessment", border_style="yellow", box=safe_box))

    return buf.getvalue()
