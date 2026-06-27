import requests

from sentinel.core.config import Config
from sentinel.models.ip_report import SourceResult
from sentinel.services.base import BaseService


class OTXService(BaseService):
    name = "otx"
    enabled = True

    def __init__(self, config: Config) -> None:
        super().__init__(config)

    def check_config(self) -> bool:
        return self.config.has_otx

    def analyze(self, ip: str, timeout: int) -> SourceResult:
        if not self.config.has_otx:
            return SourceResult(
                source_name="otx",
                status="skipped",
                data={},
                error="no API key configured",
            )

        try:
            result = self._get(
                url=f"https://otx.alienvault.com/api/v1/indicators/IPv4/{ip}/general",
                headers={
                    "X-OTX-API-KEY": self.config.otx_key,
                },
                timeout=timeout,
            )

            pulse_info = result.get("pulse_info", {})

            return SourceResult(
                source_name="otx",
                status="ok",
                data={
                    "reputation": result.get("reputation"),
                    "pulse_count": pulse_info.get("pulse_count", 0),
                },
            )

        except requests.Timeout:
            return SourceResult(
                source_name="otx",
                status="error",
                data={},
                error="request timed out",
            )
        except requests.HTTPError as e:
            return SourceResult(
                source_name="otx",
                status="error",
                data={},
                error=f"HTTP {e.response.status_code}: {e.response.reason}",
            )
        except Exception as e:
            return SourceResult(
                source_name="otx",
                status="error",
                data={},
                error=str(e),
            )
