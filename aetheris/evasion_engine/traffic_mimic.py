"""Traffic obfuscation with TLS fingerprinting."""
import time
import random
import logging
from curl_cffi import requests as curl_requests

logger = logging.getLogger(__name__)

class TLSFingerprintRotator:
    def __init__(self, impersonate: str = "chrome110"):
        self.impersonate = impersonate
        self._browsers = ["chrome110", "chrome99", "edge101", "safari15_5"]

    async def request(self, method: str, url: str, headers: dict = None, data: bytes = None):
        session = curl_requests.AsyncSession()
        response = await session.request(
            method=method,
            url=url,
            headers=headers,
            data=data,
            impersonate=self.impersonate
        )
        return response

    def rotate(self):
        self.impersonate = random.choice(self._browsers)

    def add_jitter(self, min_ms: int = 100, max_ms: int = 1000):
        delay = random.uniform(min_ms / 1000, max_ms / 1000)
        time.sleep(delay)
