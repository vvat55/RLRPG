"""Funkcje obliczające statystyki przebiegu uczenia"""

from typing import List
import numpy as np

from src.environment import RPGGridEnv


def get_item_flag_indices(env: RPGGridEnv) -> List[int]:
    """Odczyt indeksów flag przypisanych do przedmiotów we wszystkich lokacjach"""
    return [
        item.flag_idx
        for lvl_data in env.levels.values()
        for item in lvl_data["items"].values()
    ]


def count_collected_items(env: RPGGridEnv, item_indices: List[int]) -> int:
    """Zliczenie przedmiotów zebranych w danym epizodzie"""
    return sum(1 for idx in item_indices if env.flags[idx] == 0)


def moving_average(data: np.ndarray, window: int = 100) -> np.ndarray:
    """Obliczenie średniej kroczącej dla wygładzenia serii czasowej"""
    return np.convolve(data, np.ones(window) / window, mode="valid")


def compute_convergence_episode(
    win_histories: List[List[float]],
    window: int = 100,
    threshold: float = 0.90,
) -> str:
    """
    Wyznaczenie średniego numeru epizodu (i odchylenia std), w którym krocząca
    skuteczność osiąga próg 90%.
    """
    conv_episodes: List[int] = []
    for wins in win_histories:
        rolling = moving_average(np.array(wins, dtype=np.float64), window=window)
        above = np.where(rolling >= threshold)[0]
        if len(above) > 0:
            conv_episodes.append(int(above[0] + window))

    if not conv_episodes:
        return "brak"
    return f"{np.mean(conv_episodes):.0f} +- {np.std(conv_episodes):.0f}"
