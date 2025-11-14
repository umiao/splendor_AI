"""Token bank entity for Splendor game."""

from dataclasses import dataclass, field
from typing import Dict
from engine.entities.card import GemColor


@dataclass
class Bank:
    """
    Token bank management.

    Attributes:
        tokens: Available tokens in the bank
        num_players: Number of players (affects initial token counts)
    """
    num_players: int
    tokens: Dict[GemColor, int] = field(default_factory=dict)

    def __post_init__(self):
        """Initialize bank with tokens based on player count."""
        assert 2 <= self.num_players <= 4, f"Invalid num_players: {self.num_players}"

        if not self.tokens:
            # Initialize token counts based on player count
            # 2 players: 4 tokens per color, 3 players: 5, 4 players: 7
            token_counts = {2: 4, 3: 5, 4: 7}
            count = token_counts[self.num_players]

            self.tokens = {
                GemColor.WHITE: count,
                GemColor.BLUE: count,
                GemColor.GREEN: count,
                GemColor.RED: count,
                GemColor.BLACK: count,
                GemColor.GOLD: 5,  # Always 5 gold tokens
            }

    def has_tokens(self, color: GemColor, quantity: int) -> bool:
        """Check if bank has enough tokens of a color."""
        return self.tokens.get(color, 0) >= quantity

    def take_tokens(self, colors: Dict[GemColor, int]) -> bool:
        """
        Take tokens from the bank.

        Args:
            colors: Dictionary of colors to quantities

        Returns:
            True if successful, False if insufficient tokens
        """
        # Check availability
        for color, qty in colors.items():
            if not self.has_tokens(color, qty):
                return False

        # Deduct tokens
        for color, qty in colors.items():
            self.tokens[color] -= qty

        return True

    def return_tokens(self, colors: Dict[GemColor, int]):
        """Return tokens to the bank."""
        for color, qty in colors.items():
            self.tokens[color] += qty

    def copy(self) -> "Bank":
        """Create a copy of this bank."""
        bank = Bank(num_players=self.num_players)
        bank.tokens = self.tokens.copy()
        return bank

    def __repr__(self) -> str:
        token_str = ", ".join(f"{k.value[0].upper()}:{v}" for k, v in self.tokens.items())
        return f"Bank({token_str})"
