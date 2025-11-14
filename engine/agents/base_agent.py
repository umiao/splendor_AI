"""Base agent interface for Splendor."""

from abc import ABC, abstractmethod
from typing import List
from engine.core.action import Action
from engine.env.splendor_env import SplendorEnv


class BaseAgent(ABC):
    """Abstract base class for Splendor agents."""

    def __init__(self, player_id: int):
        """
        Initialize agent.

        Args:
            player_id: ID of the player this agent controls
        """
        self.player_id = player_id

    @abstractmethod
    def select_action(self, env: SplendorEnv, legal_actions: List[Action]) -> Action:
        """
        Select an action from legal actions.

        Args:
            env: Current environment state
            legal_actions: List of legal actions

        Returns:
            Selected action
        """
        pass

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(player_id={self.player_id})"
