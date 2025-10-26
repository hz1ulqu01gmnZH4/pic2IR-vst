#!/usr/bin/env python3
"""
Create a simple synthetic room image for testing the pilot
"""

from PIL import Image, ImageDraw
import numpy as np
import os

def create_simple_room(output_path='sample_images/test_room.png', size=(800, 600)):
    """
    Create a simple synthetic room for testing

    Generates a basic perspective room with:
    - Floor, walls, ceiling
    - Simple color gradients
    - Basic perspective
    """

    # Create blank image
    img = Image.new('RGB', size, color=(240, 240, 240))
    draw = ImageDraw.Draw(img)

    width, height = size

    # Define room perspective points
    # Vanishing point (roughly center)
    vp_x = width // 2
    vp_y = height // 3

    # Floor (trapezoid)
    floor_color = (180, 140, 100)  # Wood-like
    floor = [
        (0, height),  # Bottom left
        (width, height),  # Bottom right
        (int(vp_x + width * 0.3), vp_y),  # Top right (vanishing point)
        (int(vp_x - width * 0.3), vp_y),  # Top left (vanishing point)
    ]
    draw.polygon(floor, fill=floor_color)

    # Back wall (rectangle)
    wall_color = (200, 200, 180)  # Light wall
    wall = [
        (int(vp_x - width * 0.3), vp_y),  # Top left
        (int(vp_x + width * 0.3), vp_y),  # Top right
        (int(vp_x + width * 0.3), 0),  # Top right to ceiling
        (int(vp_x - width * 0.3), 0),  # Top left to ceiling
    ]
    draw.polygon(wall, fill=wall_color)

    # Left wall
    left_wall_color = (190, 190, 170)
    left_wall = [
        (0, height),  # Bottom left
        (int(vp_x - width * 0.3), vp_y),  # Top vanishing
        (int(vp_x - width * 0.3), 0),  # Top ceiling
        (0, 0),  # Top left
    ]
    draw.polygon(left_wall, fill=left_wall_color)

    # Right wall
    right_wall_color = (190, 190, 170)
    right_wall = [
        (width, height),  # Bottom right
        (int(vp_x + width * 0.3), vp_y),  # Top vanishing
        (int(vp_x + width * 0.3), 0),  # Top ceiling
        (width, 0),  # Top right
    ]
    draw.polygon(right_wall, fill=right_wall_color)

    # Add some simple furniture (rectangles for a table/window)
    # Window on back wall
    window_color = (150, 180, 220)  # Sky blue
    window = [
        (int(vp_x - 60), int(vp_y * 0.5)),
        (int(vp_x + 60), int(vp_y * 0.5)),
        (int(vp_x + 60), int(vp_y - 20)),
        (int(vp_x - 60), int(vp_y - 20)),
    ]
    draw.polygon(window, fill=window_color)

    # Add some shading for depth
    overlay = Image.new('RGB', size, (0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)

    # Darken corners
    for i in range(100):
        alpha = i / 100
        gray = int(alpha * 50)
        # Top corners
        overlay_draw.rectangle([0, 0, 100-i, 100-i], fill=(gray, gray, gray))
        overlay_draw.rectangle([width-(100-i), 0, width, 100-i], fill=(gray, gray, gray))

    # Composite with low opacity
    img = Image.blend(img, overlay, alpha=0.3)

    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path)
    print(f"✓ Created test room image: {output_path}")

    return img


def create_multiple_test_rooms():
    """Create several test rooms with different characteristics"""

    os.makedirs('sample_images', exist_ok=True)

    # Small room
    print("Creating test images...")
    create_simple_room('sample_images/small_room.png', size=(600, 400))

    # Medium room
    create_simple_room('sample_images/medium_room.png', size=(800, 600))

    # Large room
    create_simple_room('sample_images/large_room.png', size=(1000, 800))

    print()
    print("✓ Created 3 test room images in sample_images/")
    print()
    print("Next step:")
    print("  python pilot_baseline_hunyuan.py --test-suite")
    print()


if __name__ == '__main__':
    create_multiple_test_rooms()
