"""Tekstowa wizualizacja bieżącej lokacji i statystyk agenta"""

from typing import Sequence


def render_level(
    lvl_data: dict,
    flags: Sequence[int],
    x: int,
    y: int,
    hp: int,
    atk: int,
    defense: int,
    steps: int,
    max_steps: int,
) -> str:
    """Generuje wizualizację ASCII bieżącej lokacji i statystyk"""
    grid = [list(row) for row in lvl_data["grid"]]

    for (ix, iy), item in lvl_data["items"].items():
        if flags[item.flag_idx] == 1:
            grid[iy][ix] = "I"

    for (ex, ey), enemy in lvl_data["enemies"].items():
        if flags[enemy.flag_idx] == 1:
            grid[ey][ex] = "B" if enemy.is_boss else "E"

    grid[y][x] = "A"

    header = (
        f"=== {lvl_data['name']} | Krok: {steps}/{max_steps} ===\n"
        f"HP: {hp} | ATK: {atk} | DEF: {defense} | Pozycja: ({x}, {y})\n"
    )
    board = "\n".join(" ".join(row) for row in grid)
    legend = "\nLegenda: A=Agent, I=Przedmiot, E=Wróg, B=Boss, T=Pułapka, P=Portal, #=Ściana"
    return header + board + legend
