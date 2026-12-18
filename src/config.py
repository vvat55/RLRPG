"""Stałe konfiguracyjne środowiska RPGGridEnv"""

from typing import Dict, Tuple

#Wymiary siatki i limit długości epizodu
GRID_WIDTH = 8
GRID_HEIGHT = 8
DEFAULT_MAX_STEPS = 300

#Bazowe statystyki startowe postaci
INIT_HP = 20
INIT_ATK = 5
INIT_DEF = 2

#Przestrzeń akcji A = {Góra, Dół, Lewo, Prawo}
ACTION_UP = 0
ACTION_DOWN = 1
ACTION_LEFT = 2
ACTION_RIGHT = 3

ACTION_DELTAS: Dict[int, Tuple[int, int]] = {
    ACTION_UP: (0, -1),     # (dx, dy)
    ACTION_DOWN: (0, 1),
    ACTION_LEFT: (-1, 0),
    ACTION_RIGHT: (1, 0),
}

NUM_ACTIONS = len(ACTION_DELTAS)

# Wartości funkcji nagrody
REWARD_WIN = 100.0
REWARD_NEXT_LEVEL = 25.0
REWARD_ITEM = 5.0
REWARD_DEATH = -50.0
REWARD_WALL = -1.0
REWARD_STEP = -0.1
