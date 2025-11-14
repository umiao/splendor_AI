"""Standard Splendor game data (cards and nobles)."""

from typing import List, Dict
from engine.entities.card import Card, GemColor
from engine.entities.noble import Noble


def create_standard_cards() -> Dict[int, List[Card]]:
    """
    Create standard Splendor card set.

    Returns:
        Dictionary mapping tier to list of cards
    """
    cards = {1: [], 2: [], 3: []}

    # Tier 1 cards (40 total) - Low cost, low points
    tier1_specs = [
        # 0 VP cards
        (1, 0, GemColor.WHITE, {GemColor.BLUE: 3}),
        (1, 0, GemColor.WHITE, {GemColor.BLACK: 2, GemColor.BLUE: 1}),
        (1, 0, GemColor.WHITE, {GemColor.GREEN: 2, GemColor.RED: 2}),
        (1, 0, GemColor.WHITE, {GemColor.RED: 1, GemColor.BLACK: 3, GemColor.GREEN: 1}),
        (1, 0, GemColor.WHITE, {GemColor.RED: 2, GemColor.GREEN: 1, GemColor.BLACK: 1, GemColor.BLUE: 1}),
        (1, 0, GemColor.WHITE, {GemColor.GREEN: 3, GemColor.BLUE: 1, GemColor.RED: 1}),
        (1, 0, GemColor.WHITE, {GemColor.BLUE: 1, GemColor.GREEN: 2, GemColor.RED: 1, GemColor.BLACK: 1}),
        (1, 1, GemColor.WHITE, {GemColor.BLUE: 4}),

        (1, 0, GemColor.BLUE, {GemColor.WHITE: 3}),
        (1, 0, GemColor.BLUE, {GemColor.WHITE: 2, GemColor.GREEN: 1}),
        (1, 0, GemColor.BLUE, {GemColor.RED: 2, GemColor.BLACK: 2}),
        (1, 0, GemColor.BLUE, {GemColor.WHITE: 1, GemColor.GREEN: 3, GemColor.RED: 1}),
        (1, 0, GemColor.BLUE, {GemColor.WHITE: 1, GemColor.GREEN: 2, GemColor.RED: 2}),
        (1, 0, GemColor.BLUE, {GemColor.BLACK: 1, GemColor.GREEN: 2, GemColor.WHITE: 2}),
        (1, 0, GemColor.BLUE, {GemColor.WHITE: 1, GemColor.GREEN: 1, GemColor.RED: 1, GemColor.BLACK: 1}),
        (1, 1, GemColor.BLUE, {GemColor.GREEN: 4}),

        (1, 0, GemColor.GREEN, {GemColor.RED: 3}),
        (1, 0, GemColor.GREEN, {GemColor.RED: 2, GemColor.BLUE: 1}),
        (1, 0, GemColor.GREEN, {GemColor.WHITE: 2, GemColor.BLACK: 2}),
        (1, 0, GemColor.GREEN, {GemColor.BLUE: 1, GemColor.RED: 3, GemColor.BLACK: 1}),
        (1, 0, GemColor.GREEN, {GemColor.BLUE: 1, GemColor.RED: 2, GemColor.BLACK: 2}),
        (1, 0, GemColor.GREEN, {GemColor.RED: 1, GemColor.WHITE: 3, GemColor.BLUE: 1}),
        (1, 0, GemColor.GREEN, {GemColor.BLUE: 1, GemColor.WHITE: 1, GemColor.RED: 1, GemColor.BLACK: 2}),
        (1, 1, GemColor.GREEN, {GemColor.RED: 4}),

        (1, 0, GemColor.RED, {GemColor.BLACK: 3}),
        (1, 0, GemColor.RED, {GemColor.BLACK: 2, GemColor.WHITE: 1}),
        (1, 0, GemColor.RED, {GemColor.BLUE: 2, GemColor.GREEN: 2}),
        (1, 0, GemColor.RED, {GemColor.WHITE: 3, GemColor.BLUE: 1, GemColor.BLACK: 1}),
        (1, 0, GemColor.RED, {GemColor.WHITE: 2, GemColor.BLUE: 1, GemColor.GREEN: 1, GemColor.BLACK: 1}),
        (1, 0, GemColor.RED, {GemColor.BLACK: 1, GemColor.BLUE: 3, GemColor.WHITE: 1}),
        (1, 0, GemColor.RED, {GemColor.WHITE: 2, GemColor.BLUE: 2, GemColor.BLACK: 1}),
        (1, 1, GemColor.RED, {GemColor.BLACK: 4}),

        (1, 0, GemColor.BLACK, {GemColor.GREEN: 3}),
        (1, 0, GemColor.BLACK, {GemColor.GREEN: 2, GemColor.RED: 1}),
        (1, 0, GemColor.BLACK, {GemColor.WHITE: 2, GemColor.BLUE: 2}),
        (1, 0, GemColor.BLACK, {GemColor.RED: 1, GemColor.GREEN: 1, GemColor.BLUE: 3}),
        (1, 0, GemColor.BLACK, {GemColor.RED: 2, GemColor.GREEN: 1, GemColor.BLUE: 2}),
        (1, 0, GemColor.BLACK, {GemColor.GREEN: 1, GemColor.WHITE: 2, GemColor.BLUE: 2}),
        (1, 0, GemColor.BLACK, {GemColor.RED: 1, GemColor.GREEN: 1, GemColor.WHITE: 1, GemColor.BLUE: 2}),
        (1, 1, GemColor.BLACK, {GemColor.WHITE: 4}),
    ]

    for idx, (tier, points, bonus, cost) in enumerate(tier1_specs):
        cards[tier].append(Card(
            tier=tier,
            points=points,
            bonus=bonus,
            cost=cost,
            card_id=f"{tier}_{idx}"
        ))

    # Tier 2 cards (30 total) - Medium cost, medium points
    tier2_specs = [
        (2, 1, GemColor.WHITE, {GemColor.BLUE: 3, GemColor.GREEN: 2, GemColor.RED: 2}),
        (2, 1, GemColor.WHITE, {GemColor.GREEN: 3, GemColor.RED: 3}),
        (2, 2, GemColor.WHITE, {GemColor.BLUE: 5}),
        (2, 2, GemColor.WHITE, {GemColor.GREEN: 1, GemColor.RED: 4, GemColor.BLACK: 2}),
        (2, 2, GemColor.WHITE, {GemColor.RED: 5, GemColor.BLUE: 3}),
        (2, 3, GemColor.WHITE, {GemColor.WHITE: 6}),

        (2, 1, GemColor.BLUE, {GemColor.WHITE: 2, GemColor.GREEN: 2, GemColor.BLACK: 3}),
        (2, 1, GemColor.BLUE, {GemColor.WHITE: 3, GemColor.BLACK: 3}),
        (2, 2, GemColor.BLUE, {GemColor.RED: 5}),
        (2, 2, GemColor.BLUE, {GemColor.WHITE: 5, GemColor.GREEN: 3}),
        (2, 2, GemColor.BLUE, {GemColor.WHITE: 2, GemColor.RED: 1, GemColor.BLACK: 4}),
        (2, 3, GemColor.BLUE, {GemColor.BLUE: 6}),

        (2, 1, GemColor.GREEN, {GemColor.WHITE: 3, GemColor.BLUE: 2, GemColor.RED: 2}),
        (2, 1, GemColor.GREEN, {GemColor.BLUE: 3, GemColor.BLACK: 3}),
        (2, 2, GemColor.GREEN, {GemColor.BLACK: 5}),
        (2, 2, GemColor.GREEN, {GemColor.BLUE: 5, GemColor.RED: 3}),
        (2, 2, GemColor.GREEN, {GemColor.WHITE: 4, GemColor.BLUE: 2, GemColor.BLACK: 1}),
        (2, 3, GemColor.GREEN, {GemColor.GREEN: 6}),

        (2, 1, GemColor.RED, {GemColor.WHITE: 2, GemColor.RED: 2, GemColor.BLACK: 3}),
        (2, 1, GemColor.RED, {GemColor.WHITE: 3, GemColor.RED: 3}),
        (2, 2, GemColor.RED, {GemColor.WHITE: 5}),
        (2, 2, GemColor.RED, {GemColor.GREEN: 1, GemColor.BLACK: 4, GemColor.BLUE: 2}),
        (2, 2, GemColor.RED, {GemColor.BLACK: 5, GemColor.RED: 3}),
        (2, 3, GemColor.RED, {GemColor.RED: 6}),

        (2, 1, GemColor.BLACK, {GemColor.BLUE: 2, GemColor.GREEN: 3, GemColor.RED: 2}),
        (2, 1, GemColor.BLACK, {GemColor.GREEN: 3, GemColor.RED: 3}),
        (2, 2, GemColor.BLACK, {GemColor.GREEN: 5}),
        (2, 2, GemColor.BLACK, {GemColor.WHITE: 3, GemColor.GREEN: 5}),
        (2, 2, GemColor.BLACK, {GemColor.BLUE: 1, GemColor.GREEN: 4, GemColor.RED: 2}),
        (2, 3, GemColor.BLACK, {GemColor.BLACK: 6}),
    ]

    for idx, (tier, points, bonus, cost) in enumerate(tier2_specs):
        cards[tier].append(Card(
            tier=tier,
            points=points,
            bonus=bonus,
            cost=cost,
            card_id=f"{tier}_{idx}"
        ))

    # Tier 3 cards (20 total) - High cost, high points
    tier3_specs = [
        (3, 3, GemColor.WHITE, {GemColor.WHITE: 3, GemColor.BLUE: 3, GemColor.GREEN: 5, GemColor.RED: 3}),
        (3, 4, GemColor.WHITE, {GemColor.RED: 7}),
        (3, 4, GemColor.WHITE, {GemColor.RED: 6, GemColor.BLUE: 3, GemColor.BLACK: 3}),
        (3, 5, GemColor.WHITE, {GemColor.RED: 7, GemColor.BLACK: 3}),

        (3, 3, GemColor.BLUE, {GemColor.BLUE: 3, GemColor.GREEN: 3, GemColor.RED: 5, GemColor.BLACK: 3}),
        (3, 4, GemColor.BLUE, {GemColor.BLACK: 7}),
        (3, 4, GemColor.BLUE, {GemColor.WHITE: 3, GemColor.GREEN: 3, GemColor.BLACK: 6}),
        (3, 5, GemColor.BLUE, {GemColor.WHITE: 3, GemColor.BLACK: 7}),

        (3, 3, GemColor.GREEN, {GemColor.WHITE: 5, GemColor.GREEN: 3, GemColor.RED: 3, GemColor.BLACK: 3}),
        (3, 4, GemColor.GREEN, {GemColor.WHITE: 7}),
        (3, 4, GemColor.GREEN, {GemColor.WHITE: 6, GemColor.BLUE: 3, GemColor.RED: 3}),
        (3, 5, GemColor.GREEN, {GemColor.WHITE: 7, GemColor.BLUE: 3}),

        (3, 3, GemColor.RED, {GemColor.WHITE: 3, GemColor.BLUE: 5, GemColor.RED: 3, GemColor.BLACK: 3}),
        (3, 4, GemColor.RED, {GemColor.BLUE: 7}),
        (3, 4, GemColor.RED, {GemColor.WHITE: 3, GemColor.BLUE: 6, GemColor.BLACK: 3}),
        (3, 5, GemColor.RED, {GemColor.BLUE: 7, GemColor.GREEN: 3}),

        (3, 3, GemColor.BLACK, {GemColor.WHITE: 3, GemColor.BLUE: 3, GemColor.GREEN: 3, GemColor.BLACK: 5}),
        (3, 4, GemColor.BLACK, {GemColor.GREEN: 7}),
        (3, 4, GemColor.BLACK, {GemColor.WHITE: 3, GemColor.RED: 3, GemColor.GREEN: 6}),
        (3, 5, GemColor.BLACK, {GemColor.GREEN: 7, GemColor.RED: 3}),
    ]

    for idx, (tier, points, bonus, cost) in enumerate(tier3_specs):
        cards[tier].append(Card(
            tier=tier,
            points=points,
            bonus=bonus,
            cost=cost,
            card_id=f"{tier}_{idx}"
        ))

    return cards


def create_standard_nobles() -> List[Noble]:
    """
    Create standard Splendor noble set.

    Returns:
        List of 10 nobles
    """
    noble_specs = [
        ({GemColor.WHITE: 3, GemColor.BLUE: 3, GemColor.GREEN: 3}, "noble_0"),
        ({GemColor.BLUE: 3, GemColor.GREEN: 3, GemColor.RED: 3}, "noble_1"),
        ({GemColor.GREEN: 3, GemColor.RED: 3, GemColor.BLACK: 3}, "noble_2"),
        ({GemColor.RED: 3, GemColor.BLACK: 3, GemColor.WHITE: 3}, "noble_3"),
        ({GemColor.BLACK: 3, GemColor.WHITE: 3, GemColor.BLUE: 3}, "noble_4"),
        ({GemColor.WHITE: 4, GemColor.RED: 4}, "noble_5"),
        ({GemColor.BLUE: 4, GemColor.BLACK: 4}, "noble_6"),
        ({GemColor.GREEN: 4, GemColor.WHITE: 4}, "noble_7"),
        ({GemColor.RED: 4, GemColor.BLUE: 4}, "noble_8"),
        ({GemColor.BLACK: 4, GemColor.GREEN: 4}, "noble_9"),
    ]

    nobles = []
    for requirements, noble_id in noble_specs:
        nobles.append(Noble(
            noble_id=noble_id,
            points=3,
            requirements=requirements
        ))

    return nobles
