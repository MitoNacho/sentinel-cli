from sentinel.core.config import Config
from sentinel.models.ip_report import SourceResult
from sentinel.services.base import BaseService


class WhoisService(BaseService):
    name = "whois"
    enabled = False

    def __init__(self, config: Config) -> None:
        super().__init__(config)

    def check_config(self) -> bool:
        return True

    def analyze(self, ip: str, timeout: int) -> SourceResult:
        raise NotImplementedError("WhoisService will be implemented in a later phase")
