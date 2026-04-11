"""Generate assets_index.json mapping game data to asset files."""

import os
import json
from engine.data import create_standard_cards, create_standard_nobles
from engine.entities.card import GemColor


def generate_assets_index():
    """Generate assets index JSON file."""
    script_dir = os.path.dirname(__file__)
    project_dir = os.path.dirname(script_dir)
    web_public_dir = os.path.join(project_dir, 'web', 'public')
    assets_dir = os.path.join(web_public_dir, 'assets')

    print("=" * 60)
    print("GENERATING ASSETS INDEX")
    print("=" * 60)

    # Load game data
    cards = create_standard_cards()
    nobles = create_standard_nobles()

    # Build index
    index = {
        "version": "1.0.0",
        "generated": "2024-11-13",
        "cards": {},
        "nobles": []
    }

    # Map cards to assets
    # Note: This is a placeholder mapping
    # You'll need to manually verify and adjust the mapping
    # to match actual card images to game data

    print("\nMapping CARDS:")
    print("-" * 60)

    for tier in [1, 2, 3]:
        tier_cards = cards[tier]
        index["cards"][f"tier_{tier}"] = []

        for i, card in enumerate(tier_cards):
            # Placeholder: map to tier1 images for now
            # In production, you'd map each card to its correct image
            image_index = i % 90  # Wrap around available images

            card_data = {
                "id": card.card_id,
                "tier": card.tier,
                "points": card.points,
                "bonus": card.bonus.value,
                "cost": {color.value: qty for color, qty in card.cost.items()},
                "image": f"/assets/cards/card_tier1_{image_index}.png"
            }

            index["cards"][f"tier_{tier}"].append(card_data)

        print(f"  Tier {tier}: {len(tier_cards)} cards mapped")

    # Map nobles to assets
    print("\nMapping NOBLES:")
    print("-" * 60)

    for i, noble in enumerate(nobles):
        noble_data = {
            "id": noble.noble_id,
            "points": noble.points,
            "requirements": {color.value: qty for color, qty in noble.requirements.items()},
            "image": f"/assets/nobles/noble_{i}.png"
        }

        index["nobles"].append(noble_data)

    print(f"  {len(nobles)} nobles mapped")

    # Save index
    output_path = os.path.join(web_public_dir, 'assets_index.json')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(index, f, indent=2)

    print("\n" + "=" * 60)
    print("INDEX GENERATED")
    print("=" * 60)
    print(f"\nSaved to: {output_path}")
    print(f"Total cards: {sum(len(index['cards'][t]) for t in index['cards'])}")
    print(f"Total nobles: {len(index['nobles'])}")

    print("\nNOTE: Asset mapping is currently a placeholder!")
    print("You'll need to manually verify that each card ID maps to the correct image.")
    print("Update the mapping in this script to match your actual assets.")


if __name__ == "__main__":
    generate_assets_index()
