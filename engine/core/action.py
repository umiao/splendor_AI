"""Action representation for Splendor game."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional
from engine.entities.card import GemColor


class ActionType(Enum):
    """Types of actions in Splendor."""
    TAKE_TOKENS = "take_tokens"
    RESERVE = "reserve"
    BUY = "buy"


@dataclass(frozen=True)
class Action(ABC):
    """Base class for game actions."""
    action_type: ActionType
    action_id: int  # Flat discrete action space ID

    @abstractmethod
    def __repr__(self) -> str:
        pass


@dataclass(frozen=True)
class TakeTokensAction(Action):
    """
    Take token action.

    Two variants:
    1. Take 3 different colored tokens
    2. Take 2 tokens of the same color (only if 4+ available)
    """
    tokens: Dict[GemColor, int]

    def __post_init__(self):
        """Validate token action."""
        assert self.action_type == ActionType.TAKE_TOKENS
        total = sum(self.tokens.values())
        num_colors = len(self.tokens)

        # Either 3 different or 2 same
        assert (total == 3 and num_colors == 3) or (total == 2 and num_colors == 1), \
            f"Invalid token action: {self.tokens}"

        # No gold tokens can be taken directly
        assert GemColor.GOLD not in self.tokens, "Cannot take gold tokens"

    def __repr__(self) -> str:
        token_str = ", ".join(f"{v}{k.value[0].upper()}" for k, v in self.tokens.items())
        return f"TakeTokens({self.action_id}: [{token_str}])"


@dataclass(frozen=True)
class ReserveAction(Action):
    """
    Reserve a card action.

    Can reserve from:
    1. Visible cards on the table (specify tier and position)
    2. Top of a deck (specify tier only)
    """
    tier: int
    position: Optional[int]  # None means from deck

    def __post_init__(self):
        """Validate reserve action."""
        assert self.action_type == ActionType.RESERVE
        assert self.tier in [1, 2, 3], f"Invalid tier: {self.tier}"
        if self.position is not None:
            assert 0 <= self.position < 4, f"Invalid position: {self.position}"

    @property
    def from_deck(self) -> bool:
        """Check if reserving from deck."""
        return self.position is None

    def __repr__(self) -> str:
        source = f"deck" if self.from_deck else f"pos {self.position}"
        return f"Reserve({self.action_id}: T{self.tier} {source})"


@dataclass(frozen=True)
class BuyAction(Action):
    """
    Buy a card action.

    Can buy from:
    1. Visible cards on the table (specify tier and position)
    2. Reserved cards (specify reserved_index)
    """
    tier: Optional[int]
    position: Optional[int]
    reserved_index: Optional[int]

    def __post_init__(self):
        """Validate buy action."""
        assert self.action_type == ActionType.BUY

        # Either buying from table or from reserved
        from_table = self.tier is not None and self.position is not None
        from_reserved = self.reserved_index is not None

        assert from_table != from_reserved, \
            "Must buy from either table or reserved, not both or neither"

        if from_table:
            assert self.tier in [1, 2, 3], f"Invalid tier: {self.tier}"
            assert 0 <= self.position < 4, f"Invalid position: {self.position}"

        if from_reserved:
            assert 0 <= self.reserved_index < 3, \
                f"Invalid reserved_index: {self.reserved_index}"

    @property
    def from_reserved(self) -> bool:
        """Check if buying from reserved cards."""
        return self.reserved_index is not None

    def __repr__(self) -> str:
        if self.from_reserved:
            return f"Buy({self.action_id}: reserved[{self.reserved_index}])"
        return f"Buy({self.action_id}: T{self.tier} pos {self.position})"
