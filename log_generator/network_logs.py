# log_generator/network_logs.py

import random
from log_generator.base_generator import BaseLogGenerator

class NetworkLogGenerator(BaseLogGenerator):

    def generate(self, anomaly=False):
        log = self._base_log()

        log.update({
            "log_type": "NETWORK",
            "src_ip": self._random_ip(),
            "dst_ip": self._random_ip(),
            "protocol": random.choice(["TCP", "UDP", "HTTP"]),
            "bytes_sent": random.randint(200, 5000),
            "action": "ALLOW"
        })

        if anomaly:
            log["bytes_sent"] = random.randint(100000, 500000)
            log["action"] = "DENY"

        self._advance_time(random.randint(1, 3))
        return log
