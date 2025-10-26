#!/bin/bash
# Setup script for SoundSpaces dataset

set -e  # Exit on error

echo "=================================="
echo "SoundSpaces Setup Script"
echo "=================================="
echo ""

# Create project structure
echo "Creating project directories..."
mkdir -p data/soundspaces
mkdir -p data/scene_datasets/mp3d
mkdir -p models
mkdir -p outputs

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv_soundspaces" ]; then
    python3 -m venv venv_soundspaces
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
source venv_soundspaces/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install dependencies
echo "Installing Python dependencies..."
pip install torch torchvision torchaudio
pip install numpy scipy matplotlib
pip install pillow opencv-python h5py
pip install librosa soundfile
pip install tqdm wandb tensorboard

echo ""
echo "✓ Dependencies installed"
echo ""

# Clone SoundSpaces
echo "Cloning SoundSpaces repository..."
if [ ! -d "sound-spaces" ]; then
    git clone https://github.com/facebookresearch/sound-spaces.git
    cd sound-spaces
    pip install -e .
    cd ..
    echo "✓ SoundSpaces cloned and installed"
else
    echo "✓ SoundSpaces already cloned"
fi

echo ""
echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Register for Matterport3D access:"
echo "   https://niessner.github.io/Matterport/"
echo ""
echo "2. Download SoundSpaces audio data:"
echo "   cd sound-spaces"
echo "   wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds.tar.xz"
echo "   tar -xvf sounds.tar.xz"
echo ""
echo "3. Download metadata:"
echo "   wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata.tar.xz"
echo "   tar -xvf metadata.tar.xz"
echo ""
echo "4. Run verification:"
echo "   python verify_soundspaces.py"
echo ""
echo "=================================="
