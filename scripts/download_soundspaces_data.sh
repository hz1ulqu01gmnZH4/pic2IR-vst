#!/bin/bash
# Download SoundSpaces audio data (RIRs) and metadata

set -e  # Exit on error

echo "=================================="
echo "SoundSpaces Data Download"
echo "=================================="
echo ""

# Check if sound-spaces directory exists
if [ ! -d "sound-spaces" ]; then
    echo "Error: sound-spaces directory not found!"
    echo "Please run setup_soundspaces.sh first"
    exit 1
fi

cd sound-spaces

# Create data directory
echo "Creating data directory structure..."
mkdir -p data/sounds/mp3d
mkdir -p data/metadata/mp3d

echo ""
echo "=================================="
echo "Downloading SoundSpaces Audio Data"
echo "=================================="
echo ""
echo "This will download ~55K room impulse responses"
echo "Size: ~2-3 GB"
echo "Time: ~30 minutes - 2 hours (depending on connection)"
echo ""
read -p "Continue? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]
then
    echo "Download cancelled"
    exit 1
fi

echo ""
echo "Downloading sounds.tar.xz..."
if [ ! -f "sounds.tar.xz" ]; then
    wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds.tar.xz
    echo "✓ Download complete"
else
    echo "✓ sounds.tar.xz already exists, skipping download"
fi

echo ""
echo "Extracting sounds.tar.xz..."
if [ ! -d "data/sounds/mp3d" ] || [ -z "$(ls -A data/sounds/mp3d)" ]; then
    tar -xvf sounds.tar.xz
    echo "✓ Extraction complete"
else
    echo "✓ Sounds already extracted"
fi

echo ""
echo "=================================="
echo "Downloading SoundSpaces Metadata"
echo "=================================="
echo ""
echo "Size: ~50-100 MB"
echo ""

echo "Downloading metadata.tar.xz..."
if [ ! -f "metadata.tar.xz" ]; then
    wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata.tar.xz
    echo "✓ Download complete"
else
    echo "✓ metadata.tar.xz already exists, skipping download"
fi

echo ""
echo "Extracting metadata.tar.xz..."
if [ ! -d "data/metadata/mp3d" ] || [ -z "$(ls -A data/metadata/mp3d)" ]; then
    tar -xvf metadata.tar.xz
    echo "✓ Extraction complete"
else
    echo "✓ Metadata already extracted"
fi

echo ""
echo "=================================="
echo "Verifying Download"
echo "=================================="
echo ""

# Count scenes
SCENE_COUNT=$(ls -1 data/sounds/mp3d | wc -l)
echo "Scenes found: $SCENE_COUNT"

# Count total RIR files
RIR_COUNT=$(find data/sounds/mp3d -name "*.wav" | wc -l)
echo "Total RIR files: $RIR_COUNT"

# Show disk usage
SOUNDS_SIZE=$(du -sh data/sounds/mp3d | cut -f1)
echo "Disk usage (sounds): $SOUNDS_SIZE"

METADATA_SIZE=$(du -sh data/metadata/mp3d | cut -f1)
echo "Disk usage (metadata): $METADATA_SIZE"

echo ""
echo "=================================="
echo "Download Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Register for Matterport3D access (if not done yet):"
echo "   https://niessner.github.io/Matterport/"
echo ""
echo "2. While waiting for approval, explore the data:"
echo "   cd .."
echo "   python explore_soundspaces_data.py"
echo ""
echo "3. After Matterport3D approval, download scene data"
echo ""
echo "=================================="

cd ..
