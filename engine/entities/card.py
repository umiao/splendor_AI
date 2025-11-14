"""Card entity for Splendor game."""

from dataclasses import dataclass
from enum import Enum
from typing import Dict


class GemColor(Enum):
    """Gem colors in Splendor."""
    WHITE = "white"
    BLUE = "blue"
    GREEN = "green"
    RED = "red"
    BLACK = "black"
    GOLD = "gold"  # Wild card from reservations

    def __str__(self) -> str:
        return self.value


@dataclass(frozen=True)
class Card:
    """
    Immutable card entity.

    Attributes:
        tier: Card tier (1, 2, or 3)
        points: Victory points awarded
        bonus: Gem color this card provides as permanent bonus
        cost: Dictionary of gem colors to quantities needed
        card_id: Unique identifier (tier_index, e.g., "1_0" for first tier 1 card)
    """
    tier: int
    points: int
    bonus: GemColor
    cost: Dict[GemColor, int]
    card_id: str

    def __post_init__(self):
        """Validate card attributes."""
        assert self.tier in [1, 2, 3], f"Invalid tier: {self.tier}"
        assert self.points >= 0, f"Invalid points: {self.points}"
        assert self.bonus != GemColor.GOLD, "Card bonus cannot be gold"
        assert all(color != GemColor.GOLD for color in self.cost.keys()), \
            "Card cost cannot require gold"
        assert all(qty > 0 for qty in self.cost.values()), \
            "Card cost quantities must be positive"

    def can_afford(self, gems: Dict[GemColor, int]) -> bool:
        """
        Check if the card can be afforded with given gems.

        Args:
            gems: Available gems (including gold)

        Returns:
            True if affordable, False otherwise
        """
        gold_needed = 0
        for color, required in self.cost.items():
            available = gems.get(color, 0)
            if available < required:
                gold_needed += required - available

        return gold_needed <= gems.get(GemColor.GOLD, 0)

    def __repr__(self) -> str:
        cost_str = ", ".join(f"{v}{k.value[0].upper()}" for k, v in self.cost.items())
        return f"Card({self.card_id}, T{self.tier}, {self.points}VP, {self.bonus.value}, [{cost_str}])"
