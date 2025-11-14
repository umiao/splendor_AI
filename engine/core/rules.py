"""Game rules and legal move generation for Splendor."""

from typing import List, Dict, Tuple
from itertools import combinations
from engine.core.action import (
    Action, ActionType, TakeTokensAction, ReserveAction, BuyAction
)
from engine.core.game_state import GameState
from engine.entities.card import Card, GemColor
from engine.entities.noble import Noble


class Rules:
    """Static rules engine for Splendor."""

    # Token cap per player
    MAX_TOKENS = 10

    # Max reserved cards
    MAX_RESERVED = 3

    # Cards visible per tier
    CARDS_PER_TIER = 4

    @staticmethod
    def generate_legal_actions(state: GameState) -> List[Action]:
        """
        Generate all legal actions for the current player.

        Args:
            state: Current game state

        Returns:
            List of legal actions
        """
        if state.is_terminal():
            return []

        actions: List[Action] = []
        action_id = 0

        current_player = state.players[state.current_player]

        # 1. Take tokens actions
        token_actions, action_id = Rules._generate_take_token_actions(
            state, current_player, action_id
        )
        actions.extend(token_actions)

        # 2. Reserve actions
        reserve_actions, action_id = Rules._generate_reserve_actions(
            state, current_player, action_id
        )
        actions.extend(reserve_actions)

        # 3. Buy actions
        buy_actions, action_id = Rules._generate_buy_actions(
            state, current_player, action_id
        )
        actions.extend(buy_actions)

        return actions

    @staticmethod
    def _generate_take_token_actions(
        state: GameState, player: "PlayerState", start_id: int
    ) -> Tuple[List[TakeTokensAction], int]:
        """Generate legal take token actions."""
        actions = []
        action_id = start_id

        # Skip if player would exceed token cap
        if player.total_gems >= Rules.MAX_TOKENS:
            return actions, action_id

        # Get available colors (non-gold)
        available_colors = [
            color for color in [GemColor.WHITE, GemColor.BLUE, GemColor.GREEN,
                                GemColor.RED, GemColor.BLACK]
            if state.bank.tokens.get(color, 0) > 0
        ]

        # 1. Take 3 different colored tokens
        if len(available_colors) >= 3:
            for color_combo in combinations(available_colors, 3):
                # Check if all 3 colors are available
                if all(state.bank.has_tokens(c, 1) for c in color_combo):
                    tokens = {c: 1 for c in color_combo}
                    actions.append(TakeTokensAction(
                        action_type=ActionType.TAKE_TOKENS,
                        action_id=action_id,
                        tokens=tokens
                    ))
                    action_id += 1

        # 2. Take 2 tokens of the same color (only if 4+ available)
        for color in available_colors:
            if state.bank.has_tokens(color, 4):
                tokens = {color: 2}
                actions.append(TakeTokensAction(
                    action_type=ActionType.TAKE_TOKENS,
                    action_id=action_id,
                    tokens=tokens
                ))
                action_id += 1

        return actions, action_id

    @staticmethod
    def _generate_reserve_actions(
        state: GameState, player: "PlayerState", start_id: int
    ) -> Tuple[List[ReserveAction], int]:
        """Generate legal reserve actions."""
        actions = []
        action_id = start_id

        # Can't reserve if already have 3 reserved cards
        if not player.can_reserve():
            return actions, action_id

        # Reserve from visible cards
        for tier in [1, 2, 3]:
            for pos, card in enumerate(state.visible_cards[tier]):
                if card is not None:
                    actions.append(ReserveAction(
                        action_type=ActionType.RESERVE,
                        action_id=action_id,
                        tier=tier,
                        position=pos
                    ))
                    action_id += 1

        # Reserve from deck (top card)
        for tier in [1, 2, 3]:
            if not state.decks[tier].is_empty():
                actions.append(ReserveAction(
                    action_type=ActionType.RESERVE,
                    action_id=action_id,
                    tier=tier,
                    position=None  # From deck
                ))
                action_id += 1

        return actions, action_id

    @staticmethod
    def _generate_buy_actions(
        state: GameState, player: "PlayerState", start_id: int
    ) -> Tuple[List[BuyAction], int]:
        """Generate legal buy actions."""
        actions = []
        action_id = start_id

        # Combine gems and bonuses for affordability check
        available_resources = player.gems.copy()
        bonuses = player.card_bonuses

        # Add bonuses as "gems" for affordability calculation
        for color, count in bonuses.items():
            available_resources[color] = available_resources.get(color, 0) + count

        # Buy from visible cards
        for tier in [1, 2, 3]:
            for pos, card in enumerate(state.visible_cards[tier]):
                if card is not None and Rules._can_afford(card, player):
                    actions.append(BuyAction(
                        action_type=ActionType.BUY,
                        action_id=action_id,
                        tier=tier,
                        position=pos,
                        reserved_index=None
                    ))
                    action_id += 1

        # Buy from reserved cards
        for idx, card in enumerate(player.reserved):
            if Rules._can_afford(card, player):
                actions.append(BuyAction(
                    action_type=ActionType.BUY,
                    action_id=action_id,
                    tier=None,
                    position=None,
                    reserved_index=idx
                ))
                action_id += 1

        return actions, action_id

    @staticmethod
    def _can_afford(card: Card, player: "PlayerState") -> bool:
        """Check if player can afford a card."""
        gold_needed = 0

        for color, required in card.cost.items():
            # Bonuses count as payment
            bonus_count = player.card_bonuses.get(color, 0)
            gem_count = player.gems.get(color, 0)

            total_available = bonus_count + gem_count

            if total_available < required:
                gold_needed += required - total_available

        return gold_needed <= player.gems.get(GemColor.GOLD, 0)

    @staticmethod
    def apply_action(state: GameState, action: Action) -> GameState:
        """
        Apply an action to a game state (returns new state).

        Args:
            state: Current game state
            action: Action to apply

        Returns:
            New game state after action
        """
        new_state = state.copy()
        current_player = new_state.players[new_state.current_player]

        if isinstance(action, TakeTokensAction):
            Rules._apply_take_tokens(new_state, current_player, action)

        elif isinstance(action, ReserveAction):
            Rules._apply_reserve(new_state, current_player, action)

        elif isinstance(action, BuyAction):
            Rules._apply_buy(new_state, current_player, action)

        # Check for noble visits
        Rules._check_noble_visits(new_state, current_player)

        # Check if final round triggered
        new_state.check_final_round_trigger()

        # Advance to next player
        new_state.next_player()

        return new_state

    @staticmethod
    def _apply_take_tokens(state: GameState, player: "PlayerState", action: TakeTokensAction):
        """Apply take tokens action."""
        # Take tokens from bank
        state.bank.take_tokens(action.tokens)

        # Add to player
        for color, qty in action.tokens.items():
            player.gems[color] += qty

        # Handle token return if over limit
        Rules._handle_token_return(state, player)

    @staticmethod
    def _apply_reserve(state: GameState, player: "PlayerState", action: ReserveAction):
        """Apply reserve action."""
        if action.from_deck:
            # Reserve from deck
            card = state.decks[action.tier].draw()
        else:
            # Reserve from visible cards
            card = state.visible_cards[action.tier][action.position]
            state.visible_cards[action.tier][action.position] = None

            # Refill from deck
            new_card = state.decks[action.tier].draw()
            state.visible_cards[action.tier][action.position] = new_card

        if card is not None:
            player.reserved.append(card)

        # Take a gold token if available
        if state.bank.has_tokens(GemColor.GOLD, 1):
            state.bank.take_tokens({GemColor.GOLD: 1})
            player.gems[GemColor.GOLD] += 1

            # Handle token return if over limit
            Rules._handle_token_return(state, player)

    @staticmethod
    def _apply_buy(state: GameState, player: "PlayerState", action: BuyAction):
        """Apply buy action."""
        if action.from_reserved:
            # Buy from reserved
            card = player.reserved.pop(action.reserved_index)
        else:
            # Buy from visible cards
            card = state.visible_cards[action.tier][action.position]
            state.visible_cards[action.tier][action.position] = None

            # Refill from deck
            new_card = state.decks[action.tier].draw()
            state.visible_cards[action.tier][action.position] = new_card

        # Calculate payment
        payment = Rules._calculate_payment(card, player)

        # Deduct gems from player
        for color, qty in payment.items():
            player.gems[color] -= qty

        # Return gems to bank
        state.bank.return_tokens(payment)

        # Add card to player
        player.cards.append(card)

    @staticmethod
    def _calculate_payment(card: Card, player: "PlayerState") -> Dict[GemColor, int]:
        """Calculate gem payment for a card."""
        payment: Dict[GemColor, int] = {}
        gold_needed = 0

        for color, required in card.cost.items():
            # Use bonuses first (they don't count as payment)
            bonus_count = player.card_bonuses.get(color, 0)
            remaining = max(0, required - bonus_count)

            if remaining > 0:
                gem_count = player.gems.get(color, 0)
                gems_to_pay = min(gem_count, remaining)
                payment[color] = gems_to_pay

                # Track gold needed
                if gems_to_pay < remaining:
                    gold_needed += remaining - gems_to_pay

        # Add gold to payment
        if gold_needed > 0:
            payment[GemColor.GOLD] = gold_needed

        return payment

    @staticmethod
    def _check_noble_visits(state: GameState, player: "PlayerState"):
        """Check if player can attract any nobles."""
        bonuses = player.card_bonuses

        # Check each noble
        nobles_to_remove = []
        for noble in state.nobles:
            if noble.is_satisfied(bonuses):
                player.nobles.append(noble)
                nobles_to_remove.append(noble)
                break  # Can only attract one noble per turn

        # Remove attracted nobles
        for noble in nobles_to_remove:
            state.nobles.remove(noble)

    @staticmethod
    def _handle_token_return(state: GameState, player: "PlayerState"):
        """Handle token return when player exceeds limit."""
        while player.total_gems > Rules.MAX_TOKENS:
            # Deterministic policy: drop least useful token
            # Utility = frequency in affordable cards
            color_to_drop = Rules._least_useful_token(state, player)
            if color_to_drop is None:
                break

            player.gems[color_to_drop] -= 1
            state.bank.return_tokens({color_to_drop: 1})

    @staticmethod
    def _least_useful_token(state: GameState, player: "PlayerState") -> GemColor:
        """Determine least useful token color to drop."""
        # Count owned tokens (excluding those needed for reserved cards)
        token_counts = {color: player.gems.get(color, 0)
                        for color in player.gems if player.gems[color] > 0}

        if not token_counts:
            return None

        # Simple heuristic: drop gold last, otherwise drop most abundant
        if len(token_counts) == 1:
            return list(token_counts.keys())[0]

        # Prefer dropping non-gold tokens
        non_gold = {k: v for k, v in token_counts.items() if k != GemColor.GOLD}
        if non_gold:
            # Drop the color we have most of
            return max(non_gold.items(), key=lambda x: x[1])[0]

        return GemColor.GOLD
