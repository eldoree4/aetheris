"""Campaign logger to file and Elasticsearch."""
import json
import logging
from datetime import datetime
from elasticsearch import Elasticsearch

logger = logging.getLogger(__name__)

class CampaignLogger:
    def __init__(self, log_file: str = "campaign.log", elastic_host: str = None):
        self.log_file = log_file
        self.es = Elasticsearch([elastic_host]) if elastic_host else None

    def log_delivery(self, target: str, channel: str, lure: dict):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "type": "delivery",
            "target": target,
            "channel": channel,
            "subject": lure.get('subject'),
            "body": lure.get('body')
        }
        self._write(entry)

    def log_capture(self, target: str, data: dict):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "type": "capture",
            "target": target,
            "data": data
        }
        self._write(entry)

    def _write(self, entry):
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(entry) + "\n")
        if self.es:
            self.es.index(index="aetheris_logs", document=entry)
