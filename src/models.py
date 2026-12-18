"""Modele danych opisujące elementy świata gry"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    """Reprezentacja przedmiotu"""

    flag_idx: int
    name: str
    hp_bonus: int = 0
    atk_bonus: int = 0
    def_bonus: int = 0


@dataclass(frozen=True)
class Enemy:
    """Reprezentacja przeciwnika"""

    flag_idx: int
    name: str
    hp: int
    atk: int
    is_boss: bool = False
