"""Analyze media asset structure to understand sprite sheet layout."""

import os
from PIL import Image


def analyze_sprite_sheets():
    """Analyze all sprite sheets in media_asset directory."""
    media_dir = os.path.join(os.path.dirname(__file__), '..', 'media_asset')

    print("=" * 60)
    print("ANALYZING SPRITE SHEETS")
    print("=" * 60)

    # Analyze card sheets
    print("\nCARD SHEETS:")
    print("-" * 60)
    for i in range(1, 11):
        filename = f"card_{i}.png"
        filepath = os.path.join(media_dir, filename)

        if os.path.exists(filepath):
            img = Image.open(filepath)
            width, height = img.size
            print(f"{filename:15} - Size: {width}x{height} pixels")

            # Try to detect grid
            if i == 1:  # Analyze first one in detail
                print(f"  Format: {img.format}")
                print(f"  Mode: {img.mode}")

    # Analyze noble sheets
    print("\nNOBLE SHEETS:")
    print("-" * 60)
    for i in range(1, 3):
        filename = f"noble_{i}.png"
        filepath = os.path.join(media_dir, filename)

        if os.path.exists(filepath):
            img = Image.open(filepath)
            width, height = img.size
            print(f"{filename:15} - Size: {width}x{height} pixels")

            if i == 1:
                print(f"  Format: {img.format}")
                print(f"  Mode: {img.mode}")

    print("\n" + "=" * 60)
    print("RECOMMENDATIONS:")
    print("=" * 60)
    print("Based on visual inspection:")
    print("  - card_1.png appears to be 3x3 grid (9 cards)")
    print("  - noble_1.png appears to be 2x3 grid (6 nobles)")
    print("\nNext: Run slice_assets.py to extract individual images")


if __name__ == "__main__":
    analyze_sprite_sheets()
