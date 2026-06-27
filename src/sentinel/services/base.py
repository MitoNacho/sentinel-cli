from abc import ABC, abstractmethod
from typing import ClassVar

import requests

from sentinel.core.config import Config
from sentinel.models.ip_report import SourceResult


class BaseService(ABC):
    name: ClassVar[str]
    enabled: ClassVar[bool] = True

    def __init__(self, config: Config) -> None:
        self.config = config
        self._session = requests.Session()

    def _get(self, url: str, headers: dict | None = None, params: dict | None = None, timeout: int = 30) -> dict:
        resp = self._session.get(url, headers=headers, params=params, timeout=timeout)
        resp.raise_for_status()
        return resp.json()

    @abstractmethod
    def check_config(self) -> bool:
        ...

    @abstractmethod
    def analyze(self, ip: str, timeout: int) -> SourceResult:
        ...
