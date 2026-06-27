import requests

from sentinel.core.config import Config
from sentinel.models.ip_report import SourceResult
from sentinel.services.base import BaseService


class VirusTotalService(BaseService):
    name = "virustotal"
    enabled = True

    def __init__(self, config: Config) -> None:
        super().__init__(config)

    def check_config(self) -> bool:
        return self.config.has_virustotal

    def analyze(self, ip: str, timeout: int) -> SourceResult:
        if not self.config.has_virustotal:
            return SourceResult(
                source_name="virustotal",
                status="skipped",
                data={},
                error="no API key configured",
            )

        try:
            result = self._get(
                url=f"https://www.virustotal.com/api/v3/ip_addresses/{ip}",
                headers={
                    "x-apikey": self.config.virustotal_key,
                },
                timeout=timeout,
            )

            stats = result.get("data", {}).get("attributes", {}).get("last_analysis_stats", {})

            return SourceResult(
                source_name="virustotal",
                status="ok",
                data={
                    "malicious": stats.get("malicious", 0),
                    "suspicious": stats.get("suspicious", 0),
                },
            )

        except requests.Timeout:
            return SourceResult(
                source_name="virustotal",
                status="error",
                data={},
                error="request timed out",
            )
        except requests.HTTPError as e:
            return SourceResult(
                source_name="virustotal",
                status="error",
                data={},
                error=f"HTTP {e.response.status_code}: {e.response.reason}",
            )
        except Exception as e:
            return SourceResult(
                source_name="virustotal",
                status="error",
                data={},
                error=str(e),
            )
