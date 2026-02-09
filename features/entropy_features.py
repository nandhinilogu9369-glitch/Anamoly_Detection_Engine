# features/entropy_features.py

import math
from collections import defaultdict

class EntropyFeatureEngine:
    def __init__(self):
        self.counts = defaultdict(lambda: defaultdict(int))

    def update(self, entity, value):
        self.counts[entity][value] += 1
        return self.compute_entropy(entity)

    def compute_entropy(self, entity):
        total = sum(self.counts[entity].values())
        entropy = 0.0

        for count in self.counts[entity].values():
            p = count / total
            entropy -= p * math.log2(p)

        return entropy
