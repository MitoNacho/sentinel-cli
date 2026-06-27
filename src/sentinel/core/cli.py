import argparse
import sys
import traceback

from sentinel import __version__
from sentinel.core.exceptions import SentinelError, ValidationError
from sentinel.core.banner import render_banner

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sentinel",
        description="Threat intelligence CLI for SOC analysts",
        epilog="Use sentinel <command> --help for more information about a command.",
        add_help=False,
    )

    parser.add_argument(
        "-h",
        "--help",
        action="help",
        help="show this help message and exit",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"sentinel {__version__}",
        help="show the version and exit",
    )

    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        default=False,
        help="enable verbose (debug) output",
    )

    parser.add_argument(
        "--no-color",
        action="store_true",
        default=False,
        help="disable colored output",
    )

    subparsers = parser.add_subparsers(dest="command", metavar="<command>")

    ip_parser = subparsers.add_parser(
        "ip",
        help="investigate an IP address using threat intelligence sources",
        description="Gather threat intelligence data for a given IP address from multiple sources.",
    )
    ip_parser.add_argument(
        "address",
        help="IPv4 address to investigate",
    )
    ip_parser.add_argument(
        "--json",
        action="store_true",
        help="output results in JSON format instead of a table",
    )
    ip_parser.add_argument(
        "-o",
        "--output",
        metavar="FILE",
        help="write output to FILE (use '-' for stdout)",
    )
    ip_parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        metavar="SECONDS",
        help="timeout per service in seconds (default: 30)",
    )
    ip_parser.add_argument(
        "--strict",
        action="store_true",
        help="exit with error if any critical source fails",
    )

    return parser


def _print_error(error: Exception, verbose: bool, hint: str | None = None) -> None:
    print(f"Error: {error}", file=sys.stderr)
    if hint:
        print(file=sys.stderr)
        print(hint, file=sys.stderr)
    if verbose:
        print(file=sys.stderr)
        traceback.print_exc()


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    try:
        # No mostrar el banner cuando la salida sea JSON
        if not getattr(args, "json", False):
            print(render_banner(no_color=args.no_color))
        from sentinel.modules.ip import run

        sys.exit(run(args))

    except ValidationError as e:
        _print_error(
            e,
            verbose=args.verbose,
            hint="Example:\n  sentinel ip 8.8.8.8",
        )
        sys.exit(2)

    except SentinelError as e:
        _print_error(e, verbose=args.verbose)
        sys.exit(1)

    except Exception as e:
        _print_error(
            e,
            verbose=args.verbose,
            hint="Run with --verbose for detailed information.",
        )
        sys.exit(1)
