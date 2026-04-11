"""Slice sprite sheets into individual card and noble images."""

import os
import json
from PIL import Image
from engine.data import create_standard_cards, create_standard_nobles


def slice_sprite_sheet(image_path, output_dir, rows, cols, prefix, start_index=0):
    """
    Slice a sprite sheet into individual images.

    Args:
        image_path: Path to sprite sheet
        output_dir: Directory to save sliced images
        rows: Number of rows in grid
        cols: Number of columns in grid
        prefix: Prefix for output files (e.g., 'card_1_')
        start_index: Starting index for filenames

    Returns:
        List of output file paths
    """
    img = Image.open(image_path)
    width, height = img.size

    cell_width = width // cols
    cell_height = height // rows

    os.makedirs(output_dir, exist_ok=True)

    output_paths = []
    index = start_index

    for row in range(rows):
        for col in range(cols):
            left = col * cell_width
            top = row * cell_height
            right = left + cell_width
            bottom = top + cell_height

            cell = img.crop((left, top, right, bottom))

            output_filename = f"{prefix}{index}.png"
            output_path = os.path.join(output_dir, output_filename)
            cell.save(output_path)
            output_paths.append(output_path)

            print(f"  Created: {output_filename}")
            index += 1

    return output_paths


def slice_all_assets():
    """Slice all sprite sheets and create asset index."""
    script_dir = os.path.dirname(__file__)
    project_dir = os.path.dirname(script_dir)
    media_dir = os.path.join(project_dir, 'media_asset')
    web_assets_dir = os.path.join(project_dir, 'web', 'public', 'assets')

    print("=" * 60)
    print("SLICING SPRITE SHEETS")
    print("=" * 60)

    # Create output directories
    cards_dir = os.path.join(web_assets_dir, 'cards')
    nobles_dir = os.path.join(web_assets_dir, 'nobles')
    os.makedirs(cards_dir, exist_ok=True)
    os.makedirs(nobles_dir, exist_ok=True)

    # Slice card sheets (assuming 3x3 grid for tier 1)
    # Note: You may need to adjust these based on actual layout
    print("\nSlicing CARD sheets:")
    print("-" * 60)

    # For simplicity, let's assume card_1 = tier 1 (3x3 = 9 cards)
    # We have 10 sheets but standard game has 40 tier 1, 30 tier 2, 20 tier 3 cards
    # This is a simplified mapping - adjust based on actual asset organization

    card_index = 0
    for sheet_num in range(1, 11):
        sheet_path = os.path.join(media_dir, f'card_{sheet_num}.png')
        if os.path.exists(sheet_path):
            print(f"\nProcessing card_{sheet_num}.png (3x3 grid)...")
            slice_sprite_sheet(
                sheet_path,
                cards_dir,
                rows=3,
                cols=3,
                prefix=f'card_tier1_',
                start_index=card_index
            )
            card_index += 9  # 3x3 = 9 cards per sheet

    # Slice noble sheets (assuming 2x3 grid)
    print("\nSlicing NOBLE sheets:")
    print("-" * 60)

    noble_index = 0
    for sheet_num in range(1, 3):
        sheet_path = os.path.join(media_dir, f'noble_{sheet_num}.png')
        if os.path.exists(sheet_path):
            print(f"\nProcessing noble_{sheet_num}.png (2x3 grid)...")
            slice_sprite_sheet(
                sheet_path,
                nobles_dir,
                rows=3,
                cols=2,
                prefix=f'noble_',
                start_index=noble_index
            )
            noble_index += 6  # 2x3 = 6 nobles per sheet

    print("\n" + "=" * 60)
    print("SLICING COMPLETE")
    print("=" * 60)
    print(f"\nCards saved to: {cards_dir}")
    print(f"Nobles saved to: {nobles_dir}")
    print("\nNext: Run generate_index.py to create assets_index.json")


if __name__ == "__main__":
    slice_all_assets()
