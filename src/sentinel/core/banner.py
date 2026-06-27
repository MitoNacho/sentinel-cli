from io import StringIO

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import box
from rich.align import Align
from sentinel import __version__


ASCII_LOGO = r"""
 ███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗
 ██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║
 ███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║
 ╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║
 ███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗
 ╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝
"""


def render_banner(no_color: bool = False) -> str:
    buffer = StringIO()

    console = Console(
        file=buffer,
        width=80,
        no_color=no_color,
        highlight=False,
    )

    content = Text()

    content.append(ASCII_LOGO)
    content.append("\n\n")

    content.append(
        "Threat Intelligence CLI for SOC Analysts\n",
        style="bold cyan",
    )

    

    content.append(
        "Created by Nacho Naves",
        style="dim italic",
    )

    console.print(
        Panel(
            Align.center(content),
            title=f"[bold bright_cyan]Sentinel[/] • [white]v{__version__}[/]",
            title_align="center",
            border_style="bright_cyan",
            box=box.ROUNDED,
            padding=(1, 2),
        )
    )

    return buffer.getvalue()