import random
from typing import List


class BernoulliBandit:
    def __init__(self, probs: List[float]):
        self.probs = probs
        self.n_arms = len(probs)

    def pull(self, arm_index: int) -> int:
        if arm_index < 0 or arm_index >= self.n_arms:
            raise IndexError("arm_index out of range")
        return 1 if random.random() < self.probs[arm_index] else 0


class GaussianBandit:
    def __init__(self, means: List[float], std: float = 0.1):
        self.means = means
        self.std = std
        self.n_arms = len(means)

    def pull(self, arm_index: int) -> float:
        if arm_index < 0 or arm_index >= self.n_arms:
            raise IndexError("arm_index out of range")
        return random.gauss(self.means[arm_index], self.std)
