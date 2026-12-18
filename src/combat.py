"""Mechanika walki"""

import math

from .models import Enemy


def compute_combat_damage(enemy: Enemy, agent_atk: int, agent_def: int) -> int:
    """
    Deterministyczna formuła obrażeń w walce (sekcja 3.6):
    delta_HP = max(0, HP_wroga * (ATK_wroga - DEF_agenta) / ATK_agenta)
    """
    raw_damage = enemy.hp * (enemy.atk - agent_def) / agent_atk
    return max(0, int(math.ceil(raw_damage)))
