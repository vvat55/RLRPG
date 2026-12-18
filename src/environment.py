"""Główna logika deterministycznego środowiska RPGGridEnv"""

from typing import Dict, List, Optional, Tuple
import numpy as np

from . import config
from .combat import compute_combat_damage
from .levels import build_levels, count_flags
from .models import Enemy, Item
from .renderer import render_level


class RPGGridEnv:
    """
    Deterministyczne środowisko gry 2D typu RPG oparte na siatce 8x8,
    podzielone na 3 kolejne lokacje
    """

    ACTION_UP = config.ACTION_UP
    ACTION_DOWN = config.ACTION_DOWN
    ACTION_LEFT = config.ACTION_LEFT
    ACTION_RIGHT = config.ACTION_RIGHT
    ACTION_DELTAS = config.ACTION_DELTAS

    REWARD_WIN = config.REWARD_WIN
    REWARD_NEXT_LEVEL = config.REWARD_NEXT_LEVEL
    REWARD_ITEM = config.REWARD_ITEM
    REWARD_DEATH = config.REWARD_DEATH
    REWARD_WALL = config.REWARD_WALL
    REWARD_STEP = config.REWARD_STEP

    def __init__(self, max_steps: int = config.DEFAULT_MAX_STEPS):
        self.max_steps = max_steps
        self.grid_width = config.GRID_WIDTH
        self.grid_height = config.GRID_HEIGHT
        self.num_actions = config.NUM_ACTIONS

        self.init_hp = config.INIT_HP
        self.init_atk = config.INIT_ATK
        self.init_def = config.INIT_DEF

        self.levels = build_levels()
        self.num_flags = count_flags(self.levels)

        self.level: int = 1
        self.x: int = 1
        self.y: int = 1
        self.hp: int = self.init_hp
        self.atk: int = self.init_atk
        self.defense: int = self.init_def
        self.flags: List[int] = [1] * self.num_flags
        self.steps: int = 0
        self.done: bool = False

        self.reset()

    def reset(self) -> Tuple[np.ndarray, dict]:
        """Inicjalizuje nowy epizod w Lokacji 1 ze startowymi statystykami"""
        self.level = 1
        self.x, self.y = self.levels[self.level]["start"]
        self.hp = self.init_hp
        self.atk = self.init_atk
        self.defense = self.init_def
        self.flags = [1] * self.num_flags
        self.steps = 0
        self.done = False

        info = {"level": self.level, "event": "reset", "result": None}
        return self.get_state(), info

    def get_state(self) -> np.ndarray:
        """
        Zwraca pełny wektor stanu:
        s_t = [L, x, y, HP, ATK, DEF, b_1, b_2, ..., b_k] (długość 21)
        """
        state = [self.level, self.x, self.y, self.hp, self.atk, self.defense, *self.flags]
        return np.array(state, dtype=np.int32)

    def get_state_tuple(self) -> Tuple[int, ...]:
        """Zwraca stan jako niemutowalną krotkę"""
        return (self.level, self.x, self.y, self.hp, self.atk, self.defense, *self.flags)

    def get_action_mask(self) -> np.ndarray:
        """
        Zwraca binarną maskę legalnych akcji (1 = ruch możliwy, 0 = ściana/granica mapy)
        """
        mask = np.zeros(self.num_actions, dtype=np.int8)
        grid = self.levels[self.level]["grid"]
        for action, (dx, dy) in self.ACTION_DELTAS.items():
            nx, ny = self.x + dx, self.y + dy
            if 0 <= nx < self.grid_width and 0 <= ny < self.grid_height and grid[ny][nx] != "#":
                mask[action] = 1
        return mask

    def step(self, action: int) -> Tuple[np.ndarray, float, bool, bool, dict]:
        """
        Wykonuje jeden krok czasowy t -> t+1.
        Zwraca krotkę: (next_state, reward, terminated, truncated, info)
        """
        if self.done:
            raise RuntimeError("Epizod został zakończony. Wywołaj reset() przed kolejnym krokiem.")

        if action not in self.ACTION_DELTAS:
            raise ValueError(f"Nieprawidłowa akcja: {action}. Dozwolone: 0, 1, 2, 3.")

        self.steps += 1
        lvl_data = self.levels[self.level]
        grid = lvl_data["grid"]

        dx, dy = self.ACTION_DELTAS[action]
        nx, ny = self.x + dx, self.y + dy

        reward = self.REWARD_STEP
        terminated = False
        truncated = False
        info: Dict[str, Optional[object]] = {
            "level": self.level,
            "event": "move",
            "result": None,
        }

        if not (0 <= nx < self.grid_width and 0 <= ny < self.grid_height) or grid[ny][nx] == "#":
            reward = self.REWARD_WALL
            info["event"] = "wall_collision"
        else:
            self.x, self.y = nx, ny
            pos = (self.x, self.y)

            if grid[self.y][self.x] == "T":
                dmg = lvl_data["trap_damage"]
                self.hp -= dmg
                info["event"] = f"trap (-{dmg} HP)"
                if self.hp <= 0:
                    self.hp = 0
                    reward = self.REWARD_DEATH
                    terminated = True
                    info["result"] = "loss"

            elif pos in lvl_data["items"] and self.flags[lvl_data["items"][pos].flag_idx] == 1:
                item: Item = lvl_data["items"][pos]
                self.flags[item.flag_idx] = 0
                self.hp += item.hp_bonus
                self.atk += item.atk_bonus
                self.defense += item.def_bonus
                reward = self.REWARD_ITEM
                info["event"] = f"picked_up: {item.name}"

            elif pos in lvl_data["enemies"] and self.flags[lvl_data["enemies"][pos].flag_idx] == 1:
                enemy: Enemy = lvl_data["enemies"][pos]
                dmg = compute_combat_damage(enemy, self.atk, self.defense)
                self.hp -= dmg
                if self.hp <= 0:
                    self.hp = 0
                    reward = self.REWARD_DEATH
                    terminated = True
                    info["event"] = f"defeated_by: {enemy.name} (-{dmg} HP)"
                    info["result"] = "loss"
                else:
                    self.flags[enemy.flag_idx] = 0
                    if enemy.is_boss:
                        reward = self.REWARD_WIN
                        terminated = True
                        info["event"] = f"boss_defeated: {enemy.name} (-{dmg} HP)"
                        info["result"] = "win"
                    else:
                        info["event"] = f"enemy_defeated: {enemy.name} (-{dmg} HP)"

            elif lvl_data["portal"] is not None and pos == lvl_data["portal"]:
                self.level += 1
                self.x, self.y = self.levels[self.level]["start"]
                reward = self.REWARD_NEXT_LEVEL
                info["event"] = f"entered_level_{self.level}"
                info["level"] = self.level

        if not terminated and self.steps >= self.max_steps:
            truncated = True
            info["result"] = "timeout"

        self.done = terminated or truncated
        return self.get_state(), reward, terminated, truncated, info

    def render(self) -> str:
        """Deleguje generowanie widoku ASCII do modułu renderer"""
        return render_level(
            lvl_data=self.levels[self.level],
            flags=self.flags,
            x=self.x,
            y=self.y,
            hp=self.hp,
            atk=self.atk,
            defense=self.defense,
            steps=self.steps,
            max_steps=self.max_steps,
        )
