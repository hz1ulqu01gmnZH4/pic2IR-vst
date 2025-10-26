#!/bin/bash
# Quick setup for pilot using uv (fast package manager)

set -e

echo "=========================================="
echo "Pilot Setup with uv"
echo "=========================================="
echo ""

# Create directories
echo "Creating directories..."
mkdir -p sample_images pilot_output models

# Install dependencies with uv (much faster than pip!)
echo ""
echo "Installing dependencies with uv..."
uv pip install --system torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install --system numpy matplotlib pillow soundfile opencv-python

echo ""
echo "✓ Dependencies installed"
echo ""
echo "Next steps:"
echo "  1. python create_test_image.py"
echo "  2. python pilot_baseline_hunyuan.py --test-suite"
echo ""
