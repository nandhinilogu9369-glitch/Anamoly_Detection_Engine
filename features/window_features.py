# features/window_features.py

from collections import defaultdict, deque
from datetime import datetime, timedelta

class SlidingWindowFeatureEngine:
    def __init__(self, window_seconds=300):
        self.window = timedelta(seconds=window_seconds)
        self.events = defaultdict(deque)

    def _cleanup(self, key, current_time):
        while self.events[key] and self.events[key][0]["timestamp"] < current_time - self.window:
            self.events[key].popleft()

    def update(self, log):
        ts = datetime.fromisoformat(log["timestamp"])

        # Choose entity
        entity = log.get("host") or log.get("src_ip")

        record = {
            "timestamp": ts,
            "status": log.get("status", "SUCCESS"),
            "cpu": log.get("cpu_pct", 0),
            "bytes": log.get("bytes_sent", 0)
        }

        self.events[entity].append(record)
        self._cleanup(entity, ts)

        return self.compute_features(entity)

    def compute_features(self, entity):
        window_events = self.events[entity]
        total = len(window_events)

        if total == 0:
            return {}

        failures = sum(1 for e in window_events if e["status"] == "FAILED")

        return {
            "event_count": total,
            "failure_ratio": failures / total,
            "avg_cpu": sum(e["cpu"] for e in window_events) / total,
            "max_bytes": max(e["bytes"] for e in window_events)
        }
