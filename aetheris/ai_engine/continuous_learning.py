"""Store successful lure data for retraining."""
import json
import os
from datetime import datetime
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class ContinuousLearner:
    def __init__(self, data_path: str = "training_data.jsonl"):
        self.data_path = data_path
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.data_path):
            with open(self.data_path, 'w') as f:
                pass

    def record_success(self, lure: Dict, target_profile: Dict, success: bool):
        entry = {
            "lure": lure,
            "target_profile": target_profile,
            "success": success,
            "timestamp": datetime.utcnow().isoformat()
        }
        with open(self.data_path, 'a') as f:
            f.write(json.dumps(entry) + "\n")

    def get_training_data(self) -> List[Dict]:
        data = []
        with open(self.data_path) as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))
        return data

    def retrain_model(self, model_path: str):
        # Placeholder: call external training script
        import subprocess
        subprocess.run(['python', 'train.py', '--data', self.data_path, '--output', model_path], check=False)
