class SentinelError(Exception):
    """Base exception for all SentinelCLI errors."""


class ServiceError(SentinelError):
    """Base exception for service-level errors."""


class ValidationError(SentinelError):
    """Raised when input validation fails."""
