import argparse

from sentinel.core.config import load_config
from sentinel.core.orchestrator import Orchestrator
from sentinel.core.output import render as output_render
from sentinel.utils.network import validate_ip


def run(args: argparse.Namespace) -> int:
    ip = validate_ip(args.address)
    config = load_config()
    orch = Orchestrator(config)
    report = orch.investigate_ip(ip, args.timeout)
    output_render(report, args)
    if args.strict and any(s.status == "error" for s in report.sources):
        return 1
    return 0
