import requests

from sentinel.core.config import Config
from sentinel.models.ip_report import SourceResult
from sentinel.services.base import BaseService


class AbuseIPDBService(BaseService):
    name = "abuseipdb"
    enabled = True

    def __init__(self, config: Config) -> None:
        super().__init__(config)

    def check_config(self) -> bool:
        return self.config.has_abuseipdb

    def analyze(self, ip: str, timeout: int) -> SourceResult:
        if not self.config.has_abuseipdb:
            return SourceResult(
                source_name="abuseipdb",
                status="skipped",
                data={},
                error="no API key configured",
            )

        try:
            result = self._get(
                url="https://api.abuseipdb.com/api/v2/check",
                headers={
                    "Key": self.config.abuseipdb_key,
                    "Accept": "application/json",
                },
                params={
                    "ipAddress": ip,
                    "maxAgeInDays": "365",
                },
                timeout=timeout,
            )

            data = result.get("data", {})

            return SourceResult(
                source_name="abuseipdb",
                status="ok",
                data={
                    "confidence_score": data.get("confidenceScore"),
                    "total_reports": data.get("totalReports"),
                    "last_reported_at": data.get("lastReportedAt"),
                    "is_whitelisted": data.get("isWhitelisted", False),
                    "country_code": data.get("countryCode"),
                },
            )

        except requests.Timeout:
            return SourceResult(
                source_name="abuseipdb",
                status="error",
                data={},
                error="request timed out",
            )
        except requests.HTTPError as e:
            return SourceResult(
                source_name="abuseipdb",
                status="error",
                data={},
                error=f"HTTP {e.response.status_code}: {e.response.reason}",
            )
        except Exception as e:
            return SourceResult(
                source_name="abuseipdb",
                status="error",
                data={},
                error=str(e),
            )
