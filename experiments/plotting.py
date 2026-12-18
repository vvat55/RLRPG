"""Generowanie wykresów z wyników"""

from pathlib import Path
from typing import Dict, List
import matplotlib.pyplot as plt
import numpy as np

from .metrics import moving_average


def plot_curves(
    curves: Dict[str, List[List[float]]],
    ylabel: str,
    title: str,
    output_path: Path,
    window: int = 100,
    scale: float = 1.0,
) -> None:
    """Rysowanie krzywych uczenia"""
    plt.figure(figsize=(9, 5))
    for label, runs in curves.items():
        smoothed = np.array([moving_average(np.array(r) * scale, window) for r in runs])
        mean_curve = np.mean(smoothed, axis=0)
        std_curve = np.std(smoothed, axis=0)
        x_axis = np.arange(window, window + len(mean_curve))

        plt.plot(x_axis, mean_curve, linewidth=2, label=label)
        plt.fill_between(x_axis, mean_curve - std_curve, mean_curve + std_curve, alpha=0.18)

    plt.title(title, fontsize=12, fontweight="bold")
    plt.xlabel("Epizod", fontsize=11)
    plt.ylabel(ylabel, fontsize=11)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(loc="best", frameon=True)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def plot_e1_baseline_comparison(
    q_rewards_runs: List[List[float]],
    greedy_mean_reward: float,
    random_mean_reward: float,
    output_path: Path,
    window: int = 100,
) -> None:
    """Wykres E1: porównanie Q-Learning z liniami odniesienia agentów bazowych"""
    plt.figure(figsize=(9, 5))
    smoothed = np.array([moving_average(np.array(r), window) for r in q_rewards_runs])
    mean_r = np.mean(smoothed, axis=0)
    std_r = np.std(smoothed, axis=0)
    x_axis = np.arange(window, window + len(mean_r))

    plt.plot(x_axis, mean_r, linewidth=2, color="#1f77b4", label="Q-Learning (gamma=0.99)")
    plt.fill_between(x_axis, mean_r - std_r, mean_r + std_r, color="#1f77b4", alpha=0.18)
    plt.axhline(
        greedy_mean_reward,
        color="#d62728",
        linestyle="--",
        linewidth=1.8,
        label=f"Agent zachlanny BFS ({greedy_mean_reward:.1f})",
    )
    plt.axhline(
        random_mean_reward,
        color="#7f7f7f",
        linestyle=":",
        linewidth=1.8,
        label=f"Agent losowy ({random_mean_reward:.1f})",
    )
    plt.title("E1: Porownanie procesu uczenia Q-Learning z agentami bazowymi", fontsize=12, fontweight="bold")
    plt.xlabel("Epizod", fontsize=11)
    plt.ylabel(f"Sredni zwrot (okno {window} epizodow)", fontsize=11)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(loc="best", frameon=True)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()
