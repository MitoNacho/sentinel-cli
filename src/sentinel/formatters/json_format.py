import json
from datetime import datetime, timezone

from sentinel import __version__
from sentinel.models.ip_report import IPReport, SourceResult


def dump(report: IPReport) -> str:
    data = {
        "tool": "sentinel",
        "version": __version__,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "target": {
            "ip": report.ip,
            "reverse_dns": report.rdns,
            "private": report.is_private,
        },
        "risk": {
            "score": report.risk_score,
            "level": report.risk_level,
        },
        "sources": [_serialize_source(s) for s in report.sources],
    }
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def _serialize_source(source: SourceResult) -> dict:
    obj: dict = {
        "name": source.source_name,
        "status": source.status,
        "data": source.data,
    }
    if source.error is not None:
        obj["error"] = source.error
    return obj
