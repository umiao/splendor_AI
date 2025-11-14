"""Random agent that picks uniform random legal moves."""

import random
from typing import List
from engine.agents.base_agent import BaseAgent
from engine.core.action import Action
from engine.env.splendor_env import SplendorEnv


class RandomAgent(BaseAgent):
    """Agent that selects random legal moves."""

    def __init__(self, player_id: int, seed: int = None):
        """
        Initialize random agent.

        Args:
            player_id: ID of the player this agent controls
            seed: Random seed (optional)
        """
        super().__init__(player_id)
        self.rng = random.Random(seed)

    def select_action(self, env: SplendorEnv, legal_actions: List[Action]) -> Action:
        """
        Select a random legal action.

        Args:
            env: Current environment state
            legal_actions: List of legal actions

        Returns:
            Randomly selected action
        """
        assert legal_actions, "No legal actions available"
        return self.rng.choice(legal_actions)
