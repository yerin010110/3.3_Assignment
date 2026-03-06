import random
from typing import List


def select_random(n_arms: int) -> int:
    return random.randrange(n_arms)


def select_greedy(values: List[float]) -> int:
    max_value = max(values)
    candidates = [i for i, v in enumerate(values) if v == max_value]
    return random.choice(candidates)


def select_epsilon_greedy(values: List[float], epsilon: float) -> int:
    if random.random() < epsilon:
        return random.randrange(len(values))
    return select_greedy(values)
