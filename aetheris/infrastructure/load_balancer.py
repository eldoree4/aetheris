"""Load balancer for multiple proxy instances."""
import random
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class LoadBalancer:
    def __init__(self, servers: List[Dict]):
        self.servers = servers
        self.current = 0

    def get_server(self) -> str:
        total = sum(s['weight'] for s in self.servers)
        r = random.randint(1, total)
        for s in self.servers:
            if r <= s['weight']:
                return s['url']
            r -= s['weight']
        return self.servers[0]['url']

    def health_check(self):
        healthy = []
        for s in self.servers:
            try:
                # Placeholder: perform actual health check
                healthy.append(s)
            except:
                logger.warning("Server %s is down", s['url'])
        self.servers = healthy
