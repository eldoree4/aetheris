"""Check domains against threat intelligence feeds."""
import aiohttp
import asyncio
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class ThreatIntelChecker:
    def __init__(self, google_api_key: Optional[str] = None, phishtank_api_key: Optional[str] = None):
        self.google_api_key = google_api_key
        self.phishtank_api_key = phishtank_api_key

    async def check_domain(self, domain: str) -> bool:
        tasks = []
        if self.google_api_key:
            tasks.append(self._check_google(domain))
        if self.phishtank_api_key:
            tasks.append(self._check_phishtank(domain))
        if not tasks:
            return False
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for res in results:
            if isinstance(res, bool) and res:
                return True
        return False

    async def _check_google(self, domain: str) -> bool:
        url = "https://safebrowsing.googleapis.com/v4/threatMatches:find"
        payload = {
            "client": {"clientId": "aetheris", "clientVersion": "1.0"},
            "threatInfo": {
                "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE"],
                "platformTypes": ["ANY_PLATFORM"],
                "threatEntryTypes": ["URL"],
                "threatEntries": [{"url": f"http://{domain}"}, {"url": f"https://{domain}"}]
            }
        }
        params = {"key": self.google_api_key}
        async with aiohttp.ClientSession() as session:
            async with session.post(url, params=params, json=payload) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    return bool(data.get("matches"))
                return False

    async def _check_phishtank(self, domain: str) -> bool:
        # Mock implementation for demonstration
        return False
