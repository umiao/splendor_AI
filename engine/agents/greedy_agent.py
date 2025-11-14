"""Greedy agent that maximizes immediate victory points."""

from typing import List
from engine.agents.base_agent import BaseAgent
from engine.core.action import Action, ActionType, BuyAction, ReserveAction, TakeTokensAction
from engine.env.splendor_env import SplendorEnv
from engine.core.rules import Rules


class GreedyAgent(BaseAgent):
    """
    Agent that greedily maximizes immediate victory points.

    Strategy:
    1. Buy highest VP card if affordable
    2. Otherwise, reserve high VP card if possible
    3. Otherwise, take tokens toward expensive cards
    """

    def select_action(self, env: SplendorEnv, legal_actions: List[Action]) -> Action:
        """
        Select action that maximizes immediate VP gain.

        Args:
            env: Current environment state
            legal_actions: List of legal actions

        Returns:
            Greedy action
        """
        assert legal_actions, "No legal actions available"
        assert env.state is not None, "Environment not initialized"

        # Separate actions by type
        buy_actions = [a for a in legal_actions if isinstance(a, BuyAction)]
        reserve_actions = [a for a in legal_actions if isinstance(a, ReserveAction)]
        token_actions = [a for a in legal_actions if isinstance(a, TakeTokensAction)]

        # 1. Try to buy highest VP card
        if buy_actions:
            best_buy = self._best_buy_action(env, buy_actions)
            if best_buy:
                return best_buy

        # 2. Try to reserve high VP card
        if reserve_actions:
            best_reserve = self._best_reserve_action(env, reserve_actions)
            if best_reserve:
                return best_reserve

        # 3. Take tokens (preferably toward high-value cards)
        if token_actions:
            return token_actions[0]  # Simple strategy: take first available

        # Fallback: return first legal action
        return legal_actions[0]

    def _best_buy_action(self, env: SplendorEnv, buy_actions: List[BuyAction]) -> Action:
        """Find buy action with highest VP."""
        player = env.state.players[self.player_id]
        best_action = None
        best_score = -1

        for action in buy_actions:
            # Get the card
            if action.from_reserved:
                card = player.reserved[action.reserved_index]
            else:
                card = env.state.visible_cards[action.tier][action.position]

            if card is None:
                continue

            # Score = card points + potential noble points
            score = card.points

            # Check if buying this card would attract a noble
            temp_bonuses = player.card_bonuses.copy()
            temp_bonuses[card.bonus] = temp_bonuses.get(card.bonus, 0) + 1

            for noble in env.state.nobles:
                if noble.is_satisfied(temp_bonuses):
                    score += 3  # Noble worth 3 points
                    break  # Can only get one noble per turn

            if score > best_score:
                best_score = score
                best_action = action

        return best_action

    def _best_reserve_action(self, env: SplendorEnv, reserve_actions: List[ReserveAction]) -> Action:
        """Find reserve action for highest VP card."""
        best_action = None
        best_points = -1

        for action in reserve_actions:
            if action.from_deck:
                # Can't see deck cards, assign moderate value
                points = 2
            else:
                card = env.state.visible_cards[action.tier][action.position]
                if card is None:
                    continue
                points = card.points

            # Prefer tier 3 cards
            points += action.tier * 0.5

            if points > best_points:
                best_points = points
                best_action = action

        return best_action
