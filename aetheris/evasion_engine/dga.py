"""Domain Generation Algorithm."""
import hashlib
import datetime
from typing import List

class DomainGenerator:
    def __init__(self, seed: str = "aetheris", tlds: List[str] = None):
        self.seed = seed
        self.tlds = tlds or [".com", ".net", ".org", ".info"]

    def generate(self, date: datetime.date = None, count: int = 10) -> List[str]:
        if date is None:
            date = datetime.date.today()
        base = f"{self.seed}{date.strftime('%Y%m%d')}"
        domains = []
        for i in range(count):
            h = hashlib.sha256(f"{base}{i}".encode()).hexdigest()
            domain = h[:12]
            tld = self.tlds[int(h[-1], 16) % len(self.tlds)]
            domains.append(f"{domain}{tld}")
        return domains
