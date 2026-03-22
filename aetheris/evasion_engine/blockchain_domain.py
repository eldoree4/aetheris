"""Blockchain domain support (ENS, Unstoppable)."""
import requests
import logging
from eth_utils import keccak

logger = logging.getLogger(__name__)

class BlockchainDomainManager:
    def __init__(self, infura_project_id: str = None):
        self.infura_project_id = infura_project_id

    def get_ens_domain(self, name: str) -> str:
        if not self.infura_project_id:
            return None
        url = f"https://mainnet.infura.io/v3/{self.infura_project_id}"
        payload = {
            "jsonrpc": "2.0",
            "method": "eth_call",
            "params": [{
                "to": "0x00000000000C2E074eC69A0dFb2997BA6C7d2e1e",
                "data": "0x0178b8bf" + self._namehash(name).hex()
            }, "latest"],
            "id": 1
        }
        try:
            resp = requests.post(url, json=payload)
            data = resp.json()
            if 'result' in data and data['result'] != '0x':
                return f"https://{name}.limo"
        except Exception as e:
            logger.error("ENS lookup failed: %s", e)
        return None

    def _namehash(self, name: str) -> bytes:
        node = b'\x00' * 32
        if name:
            labels = name.split('.')
            for label in reversed(labels):
                label_hash = keccak(text=label)
                node = keccak(node + label_hash)
        return node
