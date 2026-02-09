# log_generator/system_logs.py

import random
from log_generator.base_generator import BaseLogGenerator

class SystemLogGenerator(BaseLogGenerator):

    def generate(self, anomaly=False):
        log = self._base_log()

        log.update({
            "log_type": "SYSTEM",
            "host": f"server-{random.randint(1,20)}",
            "user": self._random_user(),
            "process": random.choice(["ssh", "cron", "nginx", "postgres"]),
            "cpu_pct": round(random.uniform(5, 40), 2),
            "memory_pct": round(random.uniform(20, 70), 2),
            "status": "SUCCESS"
        })

        if anomaly:
            # Rare abnormal behavior
            log["cpu_pct"] = random.uniform(90, 100)
            log["memory_pct"] = random.uniform(90, 100)
            log["status"] = "FAILED"

        self._advance_time(random.randint(1, 5))
        return log
