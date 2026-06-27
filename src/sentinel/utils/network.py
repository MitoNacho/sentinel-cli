import ipaddress
import socket

from sentinel.core.exceptions import ValidationError


def validate_ip(raw: str) -> str:
    try:
        ipaddress.ip_address(raw)
    except ValueError as e:
        raise ValidationError(f"Invalid IP address: {raw}") from e
    return raw


def is_private_ip(ip: str) -> bool:
    try:
        addr = ipaddress.ip_address(ip)
        return addr.is_private
    except ValueError:
        return False


def reverse_dns(ip: str) -> str | None:
    try:
        return socket.gethostbyaddr(ip)[0]
    except socket.herror:
        return None
