"""Agent zachłanny"""

from collections import deque
import random
from typing import Tuple

from ..environment import RPGGridEnv
from .base import BaselineAgent


class GreedyPortalAgent(BaselineAgent):
    """
    Ignoruje przedmioty poboczne i wyznacza najkrótszą ścieżkę (BFS)
    bezpośrednio do portalu kolejnej lokacji omijając ściany oraz pułapki
    """

    def _get_current_goal(self, env: RPGGridEnv) -> Tuple[int, int]:
        lvl_data = env.levels[env.level]
        if lvl_data["portal"] is not None:
            return lvl_data["portal"]

        for pos, enemy in lvl_data["enemies"].items():
            if enemy.is_boss:
                return pos

        return (env.x, env.y)

    def select_action(self, env: RPGGridEnv) -> int:
        goal = self._get_current_goal(env)
        start = (env.x, env.y)
        grid = env.levels[env.level]["grid"]

        queue = deque([(start, [])])
        visited = {start}

        while queue:
            (cx, cy), path = queue.popleft()
            if (cx, cy) == goal:
                return path[0] if path else 0

            for action, (dx, dy) in env.ACTION_DELTAS.items():
                nx, ny = cx + dx, cy + dy
                in_bounds = 0 <= nx < env.grid_width and 0 <= ny < env.grid_height
                if in_bounds and (nx, ny) not in visited:
                    if grid[ny][nx] != "#" and grid[ny][nx] != "T":
                        visited.add((nx, ny))
                        queue.append(((nx, ny), path + [action]))

        return random.randint(0, env.num_actions - 1)
