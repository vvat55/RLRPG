"""Wspólny interfejs dla agentów bazowych"""

from abc import ABC, abstractmethod

from ..environment import RPGGridEnv


class BaselineAgent(ABC):
    """Klasa bazowa dla agentów nieuczących się (punktów odniesienia)"""

    @abstractmethod
    def select_action(self, env: RPGGridEnv) -> int:
        """Zwraca wybraną akcję dyskretną na podstawie bieżącego stanu środowiska"""
