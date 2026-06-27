import argparse

from sentinel.models.ip_report import IPReport
from sentinel.formatters import json_format as json_formatter
from sentinel.formatters import table as table_formatter


def render(report: IPReport, args: argparse.Namespace) -> None:
    if args.json:
        text = json_formatter.dump(report)
    else:
        text = table_formatter.render(report, no_color=args.no_color)

    if args.output and args.output != "-":
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text)
