"""Definicje trzech lokacji 8x8 oraz funkcje pomocnicze dla map"""

from typing import Dict

from .models import Enemy, Item


def build_levels() -> Dict[int, dict]:
    """
    Tworzy układ trzech map 8x8.
    Oznaczenia siatki statycznej:
    '#' - ściana, '.' - puste pole, 'T' - pułapka, 'P' - portal do kolejnej lokacji
    Współrzędne (x, y) oznaczają (kolumna, wiersz)
    """
    return {
        #LOKACJA 1
        1: {
            "name": "Lokacja 1",
            "grid": [
                "########",
                "#.....##",
                "#.###.##",
                "#.#...##",
                "#.#.#.##",
                "#..T#.##",
                "#.....P#",
                "########",
            ],
            "start": (1, 1),
            "portal": (6, 6),
            "trap_damage": 5,
            "items": {
                (5, 1): Item(0, "Drewniany miecz", atk_bonus=5),
                (3, 3): Item(1, "Tarcza", def_bonus=3),
                (1, 6): Item(2, "Mała mikstura", hp_bonus=10),
            },
            "enemies": {
                (5, 4): Enemy(3, "Słaby przeciwnik", hp=10, atk=6),
                (5, 6): Enemy(4, "Strażnik", hp=20, atk=10),
            },
        },
        #LOKACJA 2
        2: {
            "name": "Lokacja 2",
            "grid": [
                "########",
                "#..#...#",
                "#..#.#.#",
                "#.T..#.#",
                "#.##.#.#",
                "#....###",
                "#.##..P#",
                "########",
            ],
            "start": (1, 1),
            "portal": (6, 6),
            "trap_damage": 8,
            "items": {
                (6, 4): Item(5, "Żelazny miecz", atk_bonus=6),
                (1, 6): Item(6, "Zbroja", def_bonus=5),
                (4, 5): Item(7, "Duża mikstura", hp_bonus=20),
            },
            "enemies": {
                (6, 3): Enemy(8, "Wojwonik", hp=20, atk=12),
                (5, 6): Enemy(9, "Silny strażnik", hp=40, atk=16),
            },
        },
        #LOKACJA 3
        3: {
            "name": "Lokacja 3",
            "grid": [
                "########",
                "#...#..#",
                "#.#.#.##",
                "#.#T...#",
                "#.##.#.#",
                "#....#.#",
                "####...#",
                "########",
            ],
            "start": (1, 1),
            "portal": None,
            "trap_damage": 10,
            "items": {
                (6, 1): Item(10, "Wzmocnione ostrze", atk_bonus=10),
                (1, 5): Item(11, "Mocny pancerz", def_bonus=10),
                (4, 5): Item(12, "Eliksir", hp_bonus=25),
            },
            "enemies": {
                (6, 4): Enemy(13, "Rycerz", hp=30, atk=20),
                (6, 6): Enemy(14, "Boss", hp=80, atk=26, is_boss=True),
            },
        },
    }


def count_flags(levels: Dict[int, dict]) -> int:
    """Zlicza łączną liczbę flag binarnych (przedmioty + przeciwnicy)"""
    return sum(
        len(lvl["items"]) + len(lvl["enemies"])
        for lvl in levels.values()
    )
