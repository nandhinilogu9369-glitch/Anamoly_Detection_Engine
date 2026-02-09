# log_generator/base_generator.py

import random
import uuid
from datetime import datetime, timedelta

class BaseLogGenerator:
    def __init__(self, start_time, seed=42):
        random.seed(seed)
        self.current_time = start_time

    def _advance_time(self, seconds=1):
        self.current_time += timedelta(seconds=seconds)
        return self.current_time

    def _random_ip(self):
        return f"10.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

    def _random_user(self):
        return random.choice([
            "svc_backup", "admin", "user1", "user2", "etl_job", "guest"
        ])

    def _base_log(self):
        return {
            "event_id": str(uuid.uuid4()),
            "timestamp": self.current_time.isoformat()
        }
