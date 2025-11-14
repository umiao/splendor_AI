"""Deck entity for Splendor game."""

from typing import List, Optional
from engine.entities.card import Card
from engine.utils.random import SeededRandom


class Deck:
    """
    Card deck with deterministic shuffling.

    Attributes:
        tier: Deck tier (1, 2, or 3)
        cards: List of cards in the deck
        drawn: Number of cards drawn so far
    """

    def __init__(self, tier: int, cards: List[Card], rng: Optional[SeededRandom] = None):
        """
        Initialize a deck.

        Args:
            tier: Deck tier
            cards: List of cards to include
            rng: Seeded random number generator (optional)
        """
        assert tier in [1, 2, 3], f"Invalid tier: {tier}"
        self.tier = tier
        self.cards = cards.copy()
        self.drawn = 0

        # Shuffle if RNG provided
        if rng:
            rng.shuffle(self.cards)

    def draw(self) -> Optional[Card]:
        """
        Draw the top card from the deck.

        Returns:
            Card if available, None if deck is empty
        """
        if self.is_empty():
            return None

        card = self.cards[self.drawn]
        self.drawn += 1
        return card

    def is_empty(self) -> bool:
        """Check if deck is empty."""
        return self.drawn >= len(self.cards)

    def remaining(self) -> int:
        """Get number of cards remaining in deck."""
        return len(self.cards) - self.drawn

    def peek(self, index: int = 0) -> Optional[Card]:
        """
        Peek at a card without drawing it.

        Args:
            index: Index relative to current position (0 = next card)

        Returns:
            Card if available, None otherwise
        """
        pos = self.drawn + index
        if pos >= len(self.cards):
            return None
        return self.cards[pos]

    def copy(self) -> "Deck":
        """Create a copy of this deck."""
        deck = Deck(self.tier, self.cards, rng=None)
        deck.drawn = self.drawn
        return deck

    def __repr__(self) -> str:
        return f"Deck(T{self.tier}, {self.remaining()}/{len(self.cards)} remaining)"
