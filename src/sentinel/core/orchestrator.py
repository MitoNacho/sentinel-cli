import concurrent.futures
import importlib
import pkgutil

from sentinel.core.config import Config
from sentinel.core.risk_engine import calculate_risk
from sentinel.models.ip_report import IPReport, SourceResult
from sentinel.services.base import BaseService
from sentinel.utils.network import is_private_ip, reverse_dns


class Orchestrator:
    def __init__(self, config: Config) -> None:
        self.config = config
        self.services = self._discover_services()

    def _discover_services(self) -> list[BaseService]:
        services: list[BaseService] = []
        package = importlib.import_module("sentinel.services")
        for module_info in pkgutil.iter_modules(package.__path__):
            if not module_info.name.endswith("_service"):
                continue
            mod = importlib.import_module(f"sentinel.services.{module_info.name}")
            for attr_name in dir(mod):
                cls = getattr(mod, attr_name)
                if (
                    isinstance(cls, type)
                    and issubclass(cls, BaseService)
                    and cls is not BaseService
                    and not getattr(cls, "__abstractmethods__", None)
                ):
                    instance = cls(self.config)
                    if instance.enabled:
                        services.append(instance)
        return services

    def investigate_ip(self, ip: str, timeout: int) -> IPReport:
        private = is_private_ip(ip)
        rdns = reverse_dns(ip) if not private else None

        to_run = [s for s in self.services if s.check_config()]
        skipped = [s for s in self.services if not s.check_config()]

        sources: list[SourceResult] = []
        for s in skipped:
            sources.append(SourceResult(
                source_name=s.name,
                status="skipped",
                data={},
                error="no API key configured",
            ))

        if to_run:
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                futures = {pool.submit(s.analyze, ip, timeout): s for s in to_run}
                for future in concurrent.futures.as_completed(futures):
                    try:
                        result = future.result()
                        sources.append(result)
                    except Exception as e:
                        sources.append(SourceResult(
                            source_name=futures[future].name,
                            status="error",
                            data={},
                            error=str(e),
                        ))

        risk_score, risk_level = calculate_risk(sources)

        return IPReport(
            ip=ip,
            is_private=private,
            rdns=rdns,
            sources=sources,
            risk_score=risk_score,
            risk_level=risk_level,
        )
