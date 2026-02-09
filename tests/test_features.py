from datetime import datetime
from log_generator.system_logs import SystemLogGenerator
from log_generator.network_logs import NetworkLogGenerator
from features.window_features import SlidingWindowFeatureEngine
from features.entropy_features import EntropyFeatureEngine

start = datetime.now()

sys_gen = SystemLogGenerator(start)
net_gen = NetworkLogGenerator(start)

window_engine = SlidingWindowFeatureEngine(window_seconds=60)
entropy_engine = EntropyFeatureEngine()

for i in range(10):
    log = sys_gen.generate(anomaly=(i == 7))
    features = window_engine.update(log)

    user = log.get("user")
    entropy = entropy_engine.update(user, log.get("process"))

    print("LOG:", log)
    print("WINDOW FEATURES:", features)
    print("PROCESS ENTROPY:", entropy)
    print("-" * 60)
