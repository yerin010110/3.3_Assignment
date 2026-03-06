import argparse
import random
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from bandit import BernoulliBandit, GaussianBandit
from strategies import select_epsilon_greedy, select_greedy, select_random


@dataclass
class RunResult:
    cumulative_rewards: List[int]
    arm_counts: List[int]


def run_experiment(
    bandit: BernoulliBandit,
    steps: int,
    policy: Callable[[List[float]], int],
) -> RunResult:
    values = [0.0] * bandit.n_arms
    counts = [0] * bandit.n_arms
    cumulative_rewards: List[int] = []
    total_reward = 0

    for _ in range(steps):
        arm = policy(values)
        reward = bandit.pull(arm)

        counts[arm] += 1
        n = counts[arm]
        values[arm] += (reward - values[arm]) / n

        total_reward += reward
        cumulative_rewards.append(total_reward)

    return RunResult(cumulative_rewards=cumulative_rewards, arm_counts=counts)


def plot_cumulative(curves: Dict[str, List[int]], out_path: str) -> None:
    plt.figure(figsize=(8, 5))
    for label, curve in curves.items():
        plt.plot(curve, label=label)
    plt.xlabel("Step")
    plt.ylabel("Cumulative Reward")
    plt.title("Cumulative Reward by Strategy")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def plot_selection_ratio(
    arm_counts: Dict[str, List[int]],
    out_path: str,
) -> None:
    labels = list(arm_counts.keys())
    n_arms = len(next(iter(arm_counts.values())))

    plt.figure(figsize=(8, 5))
    width = 0.25
    for idx, label in enumerate(labels):
        counts = arm_counts[label]
        total = sum(counts)
        ratios = [c / total for c in counts]
        x = [i + idx * width for i in range(n_arms)]
        plt.bar(x, ratios, width=width, label=label)

    plt.xlabel("Arm")
    plt.ylabel("Selection Ratio")
    plt.title("Arm Selection Ratio by Strategy")
    plt.xticks([i + width for i in range(n_arms)], [str(i) for i in range(n_arms)])
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--reward",
        choices=["bernoulli", "gaussian"],
        default="bernoulli",
        help="Reward distribution type.",
    )
    parser.add_argument(
        "--steps",
        type=int,
        default=1000,
        help="Number of pulls per strategy.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    random.seed(args.seed)

    true_means = [0.2, 0.5, 0.1, 0.8, 0.3]
    steps = args.steps

    if args.reward == "gaussian":
        bandit = GaussianBandit(true_means, std=0.1)
    else:
        bandit = BernoulliBandit(true_means)

    results: Dict[str, RunResult] = {}

    results["Random"] = run_experiment(
        bandit,
        steps,
        policy=lambda values: select_random(len(values)),
    )

    results["Greedy"] = run_experiment(
        bandit,
        steps,
        policy=select_greedy,
    )

    epsilon = 0.1
    results["Epsilon-Greedy (0.1)"] = run_experiment(
        bandit,
        steps,
        policy=lambda values: select_epsilon_greedy(values, epsilon),
    )

    suffix = "" if args.reward == "bernoulli" else "_gaussian"

    plot_cumulative(
        {k: v.cumulative_rewards for k, v in results.items()},
        f"results/cumulative_rewards{suffix}.png",
    )

    plot_selection_ratio(
        {k: v.arm_counts for k, v in results.items()},
        f"results/selection_ratios{suffix}.png",
    )

    eps_results: Dict[str, RunResult] = {}
    for eps in [0.1, 0.01]:
        eps_results[f"Epsilon-Greedy ({eps})"] = run_experiment(
            bandit,
            steps,
            policy=lambda values, e=eps: select_epsilon_greedy(values, e),
        )

    plot_cumulative(
        {k: v.cumulative_rewards for k, v in eps_results.items()},
        f"results/epsilon_comparison{suffix}.png",
    )

    print("True means:", true_means)
    for name, result in results.items():
        print(name, "arm counts:", result.arm_counts)


if __name__ == "__main__":
    main()
