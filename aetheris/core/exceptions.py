"""Custom exceptions for Aetheris."""

class AetherisError(Exception):
    """Base exception."""
    pass

class ConfigurationError(AetherisError):
    """Configuration error."""
    pass

class ProxyError(AetherisError):
    """Proxy error."""
    pass

class DeliveryError(AetherisError):
    """Delivery error."""
    pass

class AIError(AetherisError):
    """AI engine error."""
    pass
