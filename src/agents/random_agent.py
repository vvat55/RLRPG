"""Losowy agent bazowy"""

import random

from ..environment import RPGGridEnv
from .base import BaselineAgent


class RandomAgent(BaselineAgent):

    def select_action(self, env: RPGGridEnv) -> int:
        return random.randint(0, env.num_actions - 1)
