"""Game state representation for Splendor."""

from typing import Dict, List, Optional
from engine.entities.card import Card, GemColor
from engine.entities.noble import Noble
from engine.entities.player import PlayerState
from engine.entities.bank import Bank
from engine.entities.deck import Deck
from engine.utils.hash import state_hash


class GameState:
    """
    Central game state container.

    Attributes:
        num_players: Number of players (2-4)
        players: List of player states
        bank: Token bank
        decks: Card decks by tier
        visible_cards: Cards visible on the table (4 per tier)
        nobles: Available nobles
        current_player: Index of current player
        round_number: Current round number
        final_round: Whether this is the final round
        final_round_trigger: Player who triggered final round (>= 15 VP)
    """

    def __init__(self, num_players: int = 2):
        """
        Initialize game state.

        Args:
            num_players: Number of players (2-4)
        """
        assert 2 <= num_players <= 4, f"Invalid num_players: {num_players}"

        self.num_players = num_players
        self.players = [PlayerState(player_id=i) for i in range(num_players)]
        self.bank = Bank(num_players=num_players)

        # Decks (initialized later with cards)
        self.decks: Dict[int, Deck] = {}

        # Visible cards: tier -> list of 4 cards (None if empty)
        self.visible_cards: Dict[int, List[Optional[Card]]] = {
            1: [None] * 4,
            2: [None] * 4,
            3: [None] * 4,
        }

        # Nobles (initialized later)
        self.nobles: List[Noble] = []

        # Game flow
        self.current_player = 0
        self.round_number = 1
        self.final_round = False
        self.final_round_trigger: Optional[int] = None

    def is_terminal(self) -> bool:
        """
        Check if game is over.

        Game ends after the final round completes (all players have equal turns
        after someone reaches 15 VP).
        """
        if not self.final_round:
            return False

        # Final round ends when we return to the player after the trigger
        return self.current_player == (self.final_round_trigger + 1) % self.num_players

    def winner(self) -> Optional[int]:
        """
        Determine winner.

        Returns:
            Player ID of winner, or None if game not over
        """
        if not self.is_terminal():
            return None

        # Winner is player with highest score
        # Tiebreaker: fewest cards purchased
        max_score = max(p.score for p in self.players)
        winners = [p for p in self.players if p.score == max_score]

        if len(winners) == 1:
            return winners[0].player_id

        # Tiebreaker: fewest cards
        min_cards = min(len(p.cards) for p in winners)
        winners = [p for p in winners if len(p.cards) == min_cards]

        return winners[0].player_id

    def next_player(self):
        """Advance to next player."""
        self.current_player = (self.current_player + 1) % self.num_players

        # Increment round when returning to player 0
        if self.current_player == 0:
            self.round_number += 1

    def check_final_round_trigger(self):
        """Check if current player triggered final round."""
        if self.final_round:
            return

        current = self.players[self.current_player]
        if current.score >= 15:
            self.final_round = True
            self.final_round_trigger = self.current_player

    def copy(self) -> "GameState":
        """Create a deep copy of this game state."""
        new_state = GameState(self.num_players)

        # Copy players
        new_state.players = [p.copy() for p in self.players]

        # Copy bank
        new_state.bank = self.bank.copy()

        # Copy decks
        new_state.decks = {tier: deck.copy() for tier, deck in self.decks.items()}

        # Copy visible cards
        new_state.visible_cards = {
            tier: cards.copy() for tier, cards in self.visible_cards.items()
        }

        # Copy nobles (nobles are immutable, so shallow copy is fine)
        new_state.nobles = self.nobles.copy()

        # Copy game flow state
        new_state.current_player = self.current_player
        new_state.round_number = self.round_number
        new_state.final_round = self.final_round
        new_state.final_round_trigger = self.final_round_trigger

        return new_state

    def to_dict(self) -> dict:
        """Convert state to dictionary for hashing."""
        return {
            "num_players": self.num_players,
            "current_player": self.current_player,
            "round": self.round_number,
            "final_round": self.final_round,
            "players": [
                {
                    "id": p.player_id,
                    "gems": {str(k): v for k, v in p.gems.items()},
                    "cards": [c.card_id for c in p.cards],
                    "reserved": [c.card_id for c in p.reserved],
                    "nobles": [n.noble_id for n in p.nobles],
                    "score": p.score,
                }
                for p in self.players
            ],
            "bank": {str(k): v for k, v in self.bank.tokens.items()},
            "visible_cards": {
                tier: [c.card_id if c else None for c in cards]
                for tier, cards in self.visible_cards.items()
            },
            "nobles": [n.noble_id for n in self.nobles],
            "deck_remaining": {tier: deck.remaining() for tier, deck in self.decks.items()},
        }

    def hash(self) -> str:
        """Generate deterministic hash of this state."""
        return state_hash(self.to_dict())

    def __repr__(self) -> str:
        return (f"GameState(Round {self.round_number}, Player {self.current_player}, "
                f"Final={self.final_round}, Players={self.num_players})")
