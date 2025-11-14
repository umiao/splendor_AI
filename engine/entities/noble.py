"""Noble entity for Splendor game."""

from dataclasses import dataclass
from typing import Dict
from engine.entities.card import GemColor


@dataclass(frozen=True)
class Noble:
    """
    Immutable noble entity.

    Attributes:
        noble_id: Unique identifier (e.g., "noble_0")
        points: Victory points awarded (always 3 in standard Splendor)
        requirements: Dictionary of gem colors to card bonus quantities needed
    """
    noble_id: str
    points: int
    requirements: Dict[GemColor, int]

    def __post_init__(self):
        """Validate noble attributes."""
        assert self.points == 3, f"Noble points must be 3, got {self.points}"
        assert all(color != GemColor.GOLD for color in self.requirements.keys()), \
            "Noble requirements cannot include gold"
        assert all(qty > 0 for qty in self.requirements.values()), \
            "Noble requirement quantities must be positive"

    def is_satisfied(self, card_bonuses: Dict[GemColor, int]) -> bool:
        """
        Check if a player satisfies this noble's requirements.

        Args:
            card_bonuses: Dictionary of gem colors to card bonus counts

        Returns:
            True if requirements are met, False otherwise
        """
        for color, required in self.requirements.items():
            if card_bonuses.get(color, 0) < required:
                return False
        return True

    def __repr__(self) -> str:
        req_str = ", ".join(f"{v}{k.value[0].upper()}" for k, v in self.requirements.items())
        return f"Noble({self.noble_id}, {self.points}VP, [{req_str}])"
