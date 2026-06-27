from dataclasses import dataclass
from os import environ

from dotenv import load_dotenv


@dataclass
class Config:
    virustotal_key: str = ""
    abuseipdb_key: str = ""
    otx_key: str = ""

    @property
    def has_virustotal(self) -> bool:
        return bool(self.virustotal_key)

    @property
    def has_abuseipdb(self) -> bool:
        return bool(self.abuseipdb_key)

    @property
    def has_otx(self) -> bool:
        return bool(self.otx_key)


def load_config() -> Config:
    load_dotenv()
    return Config(
        virustotal_key=environ.get("SENTINEL_VIRUSTOTAL_KEY", ""),
        abuseipdb_key=environ.get("SENTINEL_ABUSEIPDB_KEY", ""),
        otx_key=environ.get("SENTINEL_OTX_KEY", ""),
    )
