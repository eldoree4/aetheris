"""Residential proxy management."""
import requests
import logging

logger = logging.getLogger(__name__)

class ResidentialProxyManager:
    def __init__(self, api_key: str, service: str = "brightdata"):
        self.api_key = api_key
        self.service = service
        self.proxy_pool = []

    def get_proxy(self) -> str:
        if not self.proxy_pool:
            self._refresh_pool()
        return self.proxy_pool.pop(0)

    def _refresh_pool(self):
        if self.service == "brightdata":
            resp = requests.get(
                "https://api.brightdata.com/zone/zone_name/proxy_list",
                headers={"Authorization": f"Bearer {self.api_key}"}
            )
            proxies = resp.json().get('proxies', [])
            self.proxy_pool = proxies
