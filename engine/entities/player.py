"""Player state entity for Splendor game."""

from dataclasses import dataclass, field
from typing import Dict, List
from engine.entities.card import Card, GemColor
from engine.entities.noble import Noble


@dataclass
class PlayerState:
    """
    Mutable player state.

    Attributes:
        player_id: Player identifier (0, 1, 2, or 3)
        gems: Current gem tokens held
        cards: Purchased cards
        reserved: Reserved cards (max 3)
        nobles: Nobles acquired
        score: Current victory points
    """
    player_id: int
    gems: Dict[GemColor, int] = field(default_factory=lambda: {
        GemColor.WHITE: 0,
        GemColor.BLUE: 0,
        GemColor.GREEN: 0,
        GemColor.RED: 0,
        GemColor.BLACK: 0,
        GemColor.GOLD: 0,
    })
    cards: List[Card] = field(default_factory=list)
    reserved: List[Card] = field(default_factory=list)
    nobles: List[Noble] = field(default_factory=list)

    def __post_init__(self):
        """Validate player ID."""
        assert 0 <= self.player_id < 4, f"Invalid player_id: {self.player_id}"

    @property
    def score(self) -> int:
        """Calculate total victory points."""
        card_points = sum(card.points for card in self.cards)
        noble_points = sum(noble.points for noble in self.nobles)
        return card_points + noble_points

    @property
    def total_gems(self) -> int:
        """Calculate total number of gem tokens held."""
        return sum(self.gems.values())

    @property
    def card_bonuses(self) -> Dict[GemColor, int]:
        """Calculate permanent bonuses from purchased cards."""
        bonuses: Dict[GemColor, int] = {
            GemColor.WHITE: 0,
            GemColor.BLUE: 0,
            GemColor.GREEN: 0,
            GemColor.RED: 0,
            GemColor.BLACK: 0,
        }
        for card in self.cards:
            bonuses[card.bonus] += 1
        return bonuses

    def can_reserve(self) -> bool:
        """Check if player can reserve another card (max 3)."""
        return len(self.reserved) < 3

    def copy(self) -> "PlayerState":
        """Create a deep copy of this player state."""
        return PlayerState(
            player_id=self.player_id,
            gems=self.gems.copy(),
            cards=self.cards.copy(),
            reserved=self.reserved.copy(),
            nobles=self.nobles.copy(),
        )

    def __repr__(self) -> str:
        gem_str = ", ".join(f"{v}{k.value[0].upper()}" for k, v in self.gems.items() if v > 0)
        return (f"Player{self.player_id}(Score={self.score}, Gems=[{gem_str}], "
                f"Cards={len(self.cards)}, Reserved={len(self.reserved)}, Nobles={len(self.nobles)})")
