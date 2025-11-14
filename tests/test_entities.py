"""Tests for entity classes."""

import pytest
from engine.entities.card import Card, GemColor
from engine.entities.noble import Noble
from engine.entities.player import PlayerState
from engine.entities.bank import Bank


class TestCard:
    """Tests for Card entity."""

    def test_card_creation(self):
        """Test basic card creation."""
        card = Card(
            tier=1,
            points=1,
            bonus=GemColor.WHITE,
            cost={GemColor.BLUE: 3},
            card_id="1_0"
        )
        assert card.tier == 1
        assert card.points == 1
        assert card.bonus == GemColor.WHITE

    def test_card_affordability(self):
        """Test card affordability check."""
        card = Card(
            tier=1,
            points=0,
            bonus=GemColor.WHITE,
            cost={GemColor.BLUE: 3, GemColor.RED: 2},
            card_id="1_0"
        )

        # Can afford
        assert card.can_afford({GemColor.BLUE: 3, GemColor.RED: 2})

        # Can afford with gold
        assert card.can_afford({GemColor.BLUE: 2, GemColor.RED: 2, GemColor.GOLD: 1})

        # Cannot afford
        assert not card.can_afford({GemColor.BLUE: 1, GemColor.RED: 1})


class TestNoble:
    """Tests for Noble entity."""

    def test_noble_creation(self):
        """Test basic noble creation."""
        noble = Noble(
            noble_id="noble_0",
            points=3,
            requirements={GemColor.WHITE: 3, GemColor.BLUE: 3}
        )
        assert noble.points == 3
        assert noble.noble_id == "noble_0"

    def test_noble_satisfaction(self):
        """Test noble requirement satisfaction."""
        noble = Noble(
            noble_id="noble_0",
            points=3,
            requirements={GemColor.WHITE: 3, GemColor.BLUE: 3}
        )

        # Satisfied
        assert noble.is_satisfied({GemColor.WHITE: 3, GemColor.BLUE: 3})
        assert noble.is_satisfied({GemColor.WHITE: 4, GemColor.BLUE: 3})

        # Not satisfied
        assert not noble.is_satisfied({GemColor.WHITE: 2, GemColor.BLUE: 3})


class TestPlayerState:
    """Tests for PlayerState entity."""

    def test_player_creation(self):
        """Test basic player creation."""
        player = PlayerState(player_id=0)
        assert player.player_id == 0
        assert player.score == 0
        assert player.total_gems == 0

    def test_player_score_calculation(self):
        """Test score calculation."""
        player = PlayerState(player_id=0)

        card1 = Card(1, 1, GemColor.WHITE, {}, "1_0")
        card2 = Card(2, 2, GemColor.BLUE, {}, "2_0")
        player.cards = [card1, card2]

        noble = Noble("noble_0", 3, {})
        player.nobles = [noble]

        assert player.score == 6  # 1 + 2 + 3

    def test_card_bonuses(self):
        """Test card bonus calculation."""
        player = PlayerState(player_id=0)

        card1 = Card(1, 0, GemColor.WHITE, {}, "1_0")
        card2 = Card(1, 0, GemColor.WHITE, {}, "1_1")
        card3 = Card(1, 0, GemColor.BLUE, {}, "1_2")
        player.cards = [card1, card2, card3]

        bonuses = player.card_bonuses
        assert bonuses[GemColor.WHITE] == 2
        assert bonuses[GemColor.BLUE] == 1


class TestBank:
    """Tests for Bank entity."""

    def test_bank_initialization_2p(self):
        """Test bank initialization for 2 players."""
        bank = Bank(num_players=2)
        assert bank.tokens[GemColor.WHITE] == 4
        assert bank.tokens[GemColor.GOLD] == 5

    def test_bank_initialization_4p(self):
        """Test bank initialization for 4 players."""
        bank = Bank(num_players=4)
        assert bank.tokens[GemColor.WHITE] == 7
        assert bank.tokens[GemColor.GOLD] == 5

    def test_token_transactions(self):
        """Test taking and returning tokens."""
        bank = Bank(num_players=2)

        # Take tokens
        assert bank.take_tokens({GemColor.WHITE: 2})
        assert bank.tokens[GemColor.WHITE] == 2

        # Return tokens
        bank.return_tokens({GemColor.WHITE: 1})
        assert bank.tokens[GemColor.WHITE] == 3

        # Insufficient tokens
        assert not bank.take_tokens({GemColor.WHITE: 10})


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
