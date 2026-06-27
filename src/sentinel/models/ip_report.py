from dataclasses import dataclass, field
from typing import Literal


@dataclass(frozen=True)
class SourceResult:
    source_name: str
    status: Literal["ok", "error", "skipped"]
    data: dict = field(default_factory=dict)
    error: str | None = None


@dataclass(frozen=True)
class IPReport:
    ip: str
    is_private: bool
    rdns: str | None
    sources: list[SourceResult]
    risk_score: int = 0
    risk_level: str = "unknown"
