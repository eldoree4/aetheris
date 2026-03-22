"""Redis queue for task distribution."""
import redis
import json
import logging
from typing import Optional, Dict, Callable

logger = logging.getLogger(__name__)

class QueueManager:
    def __init__(self, redis_config: dict):
        self.redis = redis.Redis(**redis_config)
        self.queue_name = "aetheris_tasks"

    def add_task(self, task: dict):
        self.redis.rpush(self.queue_name, json.dumps(task))

    def get_task(self, block: bool = True, timeout: int = 5) -> Optional[dict]:
        if block:
            result = self.redis.blpop(self.queue_name, timeout=timeout)
            if result:
                return json.loads(result[1])
        else:
            result = self.redis.lpop(self.queue_name)
            if result:
                return json.loads(result)
        return None

    def worker_loop(self, handler_map: Dict[str, Callable]):
        while True:
            task = self.get_task(block=True)
            if task:
                task_type = task.get('type')
                if task_type in handler_map:
                    try:
                        handler_map[task_type](task.get('data'))
                    except Exception as e:
                        logger.error("Task %s failed: %s", task_type, e)
                else:
                    logger.warning("No handler for task type %s", task_type)
