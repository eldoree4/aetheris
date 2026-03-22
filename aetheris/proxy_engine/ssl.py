"""SSL context creation."""
import ssl
import logging

logger = logging.getLogger(__name__)

def create_ssl_context(cert_path: str) -> ssl.SSLContext:
    context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    try:
        context.load_cert_chain(cert_path)
    except Exception as e:
        logger.error("Failed to load SSL cert: %s", e)
        raise
    return context
