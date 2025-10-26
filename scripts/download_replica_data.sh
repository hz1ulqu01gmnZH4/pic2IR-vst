#!/bin/bash

# Download Replica dataset (SoundSpaces RIRs + 3D scenes)
# No approval needed - can start immediately!

set -e

echo "========================================"
echo "Downloading Replica Dataset for SoundSpaces"
echo "========================================"
echo ""
echo "This script downloads:"
echo "  - Replica room impulse responses (~81 GB)"
echo "  - Replica metadata"
echo "  - Replica 3D scenes (~10 GB)"
echo ""
echo "Total download: ~91 GB"
echo "Time estimate: 1-3 hours (depending on connection)"
echo ""

# Check if sound-spaces directory exists
if [ ! -d "sound-spaces" ]; then
    echo "❌ Error: sound-spaces directory not found!"
    echo "Please run ./setup_soundspaces.sh first"
    exit 1
fi

# Create data directories
echo "Creating directories..."
mkdir -p sound-spaces/data
mkdir -p data/scene_datasets

echo ""
echo "========================================"
echo "Step 1: Downloading Replica RIRs (~81 GB)"
echo "========================================"
echo ""

cd sound-spaces/data

# Download Replica RIRs
if [ -f "sounds_replica.tar.xz" ]; then
    echo "✓ sounds_replica.tar.xz already exists, skipping download"
else
    echo "Downloading Replica RIRs..."
    wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds_replica.tar.xz
    echo "✓ Download complete"
fi

# Extract
if [ -d "sounds/replica" ]; then
    echo "✓ Replica sounds already extracted"
else
    echo "Extracting sounds_replica.tar.xz..."
    tar -xvf sounds_replica.tar.xz
    echo "✓ Extraction complete"
fi

echo ""
echo "========================================"
echo "Step 2: Downloading Replica Metadata"
echo "========================================"
echo ""

# Download metadata
if [ -f "metadata_replica.tar.xz" ]; then
    echo "✓ metadata_replica.tar.xz already exists, skipping download"
else
    echo "Downloading Replica metadata..."
    wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata_replica.tar.xz
    echo "✓ Download complete"
fi

# Extract
if [ -d "metadata/replica" ]; then
    echo "✓ Replica metadata already extracted"
else
    echo "Extracting metadata_replica.tar.xz..."
    tar -xvf metadata_replica.tar.xz
    echo "✓ Extraction complete"
fi

echo ""
echo "========================================"
echo "Step 3: Downloading Replica 3D Scenes (~10 GB)"
echo "========================================"
echo ""

cd ../../data/scene_datasets

# Download Replica scenes
if [ -f "ReplicaDataset.zip" ]; then
    echo "✓ ReplicaDataset.zip already exists, skipping download"
else
    echo "Downloading Replica 3D scenes..."
    wget http://dl.fbaipublicfiles.com/habitat/ReplicaDataset.zip
    echo "✓ Download complete"
fi

# Extract
if [ -d "ReplicaDataset" ]; then
    echo "✓ Replica scenes already extracted"
else
    echo "Extracting ReplicaDataset.zip..."
    unzip ReplicaDataset.zip
    echo "✓ Extraction complete"
fi

cd ../..

echo ""
echo "========================================"
echo "✅ Replica Download Complete!"
echo "========================================"
echo ""

# Count scenes
SCENE_COUNT=$(find sound-spaces/data/sounds/replica -maxdepth 1 -type d 2>/dev/null | wc -l)
echo "Replica scenes found: $SCENE_COUNT"

# Check for RIR files
RIR_COUNT=$(find sound-spaces/data/sounds/replica -name "*.wav" 2>/dev/null | wc -l)
echo "RIR files found: $RIR_COUNT"

# Check 3D scenes
MESH_COUNT=$(find data/scene_datasets/ReplicaDataset -name "*.glb" -o -name "*.ply" 2>/dev/null | wc -l)
echo "3D scene files found: $MESH_COUNT"

echo ""
echo "Next steps:"
echo "1. Activate environment:"
echo "   source venv_soundspaces/bin/activate"
echo ""
echo "2. Explore the data:"
echo "   python explore_soundspaces_data.py"
echo "   (Update script to point to Replica dataset)"
echo ""
echo "3. Start training on Replica!"
echo ""
echo "💡 Tip: While you train on Replica, register for Matterport3D to add more data later:"
echo "   https://niessner.github.io/Matterport/"
echo ""
