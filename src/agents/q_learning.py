"""Tablicowy agent Q-Learning z rzadką tablicą Q opartą na słowniku"""

from collections import defaultdict
import random
from typing import Dict, Optional, Tuple
import numpy as np


StateTuple = Tuple[int, ...]


class QLearningAgent:
    """
    Agent uczący się metodą off-policy TD control (Q-Learning)
    ze strategią eksploracji epsilon-zachłanną oraz opcjonalnym maskowaniem akcji
    """

    def __init__(
        self,
        num_actions: int = 4,
        alpha: float = 0.2,
        gamma: float = 0.99,
        eps_start: float = 1.0,
        eps_end: float = 0.02,
        eps_decay: float = 0.9985,
    ):
        self.num_actions = num_actions
        self.alpha = alpha
        self.gamma = gamma
        self.eps = eps_start
        self.eps_end = eps_end
        self.eps_decay = eps_decay
        self.q_table: Dict[StateTuple, np.ndarray] = defaultdict(
            lambda: np.zeros(self.num_actions, dtype=np.float64)
        )

    def select_action(
        self,
        state: StateTuple,
        action_mask: Optional[np.ndarray] = None,
        training: bool = True,
    ) -> int:
        """
        Wybiera akcję zgodnie ze strategią epsilon-zachłanną
        Jeśli przekazano action_mask (1 = ruch legalny, 0 = ściana/granica),
        wybór jest ograniczony do dozwolonych akcji
        """
        if action_mask is not None:
            valid_actions = np.flatnonzero(action_mask == 1)
            if len(valid_actions) > 0:
                if training and random.random() < self.eps:
                    return int(np.random.choice(valid_actions))

                q_values = self.q_table[state]
                valid_q = q_values[valid_actions]
                max_q = np.max(valid_q)
                best_actions = valid_actions[np.flatnonzero(valid_q == max_q)]
                return int(np.random.choice(best_actions))

        if training and random.random() < self.eps:
            return random.randint(0, self.num_actions - 1)

        q_values = self.q_table[state]
        max_q = np.max(q_values)
        best_actions = np.flatnonzero(q_values == max_q)
        return int(np.random.choice(best_actions))

    def update(
        self,
        state: StateTuple,
        action: int,
        reward: float,
        next_state: StateTuple,
        terminated: bool,
    ) -> None:
        """Aktualizuje estymatę Q(s, a) dla Q-Learning"""
        best_next_q = 0.0 if terminated else float(np.max(self.q_table[next_state]))
        td_target = reward + self.gamma * best_next_q
        self.q_table[state][action] += self.alpha * (td_target - self.q_table[state][action])

    def decay_epsilon(self) -> None:
        """Zmniejsza współczynnik eksploracji epsilon po zakończeniu epizodu"""
        self.eps = max(self.eps_end, self.eps * self.eps_decay)
