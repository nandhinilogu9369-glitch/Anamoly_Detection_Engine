from datetime import datetime
from log_generator.system_logs import SystemLogGenerator
from log_generator.network_logs import NetworkLogGenerator

start = datetime.now()

sys_gen = SystemLogGenerator(start)
net_gen = NetworkLogGenerator(start)

for i in range(5):
    print(sys_gen.generate())
    print(net_gen.generate(anomaly=(i == 4)))
