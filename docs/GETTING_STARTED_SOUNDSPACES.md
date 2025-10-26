# Getting Started with SoundSpaces Dataset

This guide will help you download, explore, and use the SoundSpaces dataset for training your pic2IR-VST model.

---

## Overview

**SoundSpaces** provides:
- **55,000 audio-visual samples**
  - Training: 49,430
  - Validation: 2,700
  - Test: 2,600
- **82 real scanned residential environments** (Matterport3D)
- **RGB-D images** with depth information
- **Simulated room impulse responses** (geometric acoustics)
- **Diverse room types**: living rooms, bedrooms, kitchens, bathrooms, etc.

---

## Step 1: Installation

### Prerequisites

```bash
# Python 3.7+
python --version

# Create virtual environment
python -m venv venv_soundspaces
source venv_soundspaces/bin/activate  # On Windows: venv_soundspaces\Scripts\activate

# Install dependencies
pip install --upgrade pip
```

### Install SoundSpaces

```bash
# Clone repository
git clone https://github.com/facebookresearch/sound-spaces.git
cd sound-spaces

# Install package
pip install -e .

# Install additional dependencies
pip install numpy scipy matplotlib torch torchvision torchaudio
pip install pillow opencv-python h5py
pip install librosa soundfile
```

---

## Step 2: Download Matterport3D Dataset

SoundSpaces uses Matterport3D for visual data. You need academic access.

### Register for Matterport3D

1. Go to: https://niessner.github.io/Matterport/
2. Fill out the Terms of Use agreement (academic use)
3. Wait for approval email (usually 1-2 days)
4. Download access instructions will be provided

### Download Matterport3D Data

Once approved:

```bash
# Create data directory
mkdir -p data/scene_datasets/mp3d

# Download using provided script (from Matterport3D team)
# This will download the scenes used by SoundSpaces
python download_mp.py -o data/scene_datasets/mp3d --task habitat

# Or download specific scenes (82 scenes used by SoundSpaces)
# The SoundSpaces repo includes a list of required scene IDs
```

**Note**: Full Matterport3D is large (~1TB). You can start with a subset of scenes.

---

## Step 3: Download SoundSpaces Audio Data

```bash
# Download pre-computed RIRs and metadata
cd sound-spaces

# Download audio data (RIRs)
wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds.tar.xz
tar -xvf sounds.tar.xz

# Download metadata
wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata.tar.xz
tar -xvf metadata.tar.xz

# Expected directory structure:
# sound-spaces/
#   data/
#     sounds/
#       mp3d/
#         [scene_id]/
#           [source_receiver_positions].wav
#     metadata/
#       mp3d/
#         [scene_id].json
```

---

## Step 4: Explore the Dataset

### Dataset Structure

```python
import os
import json
import numpy as np
import soundfile as sf
from PIL import Image
import matplotlib.pyplot as plt

# Paths
SOUNDSPACES_ROOT = "./sound-spaces"
MP3D_ROOT = "./data/scene_datasets/mp3d"
SOUNDS_DIR = os.path.join(SOUNDSPACES_ROOT, "data/sounds/mp3d")
METADATA_DIR = os.path.join(SOUNDSPACES_ROOT, "data/metadata/mp3d")

# List available scenes
scenes = os.listdir(SOUNDS_DIR)
print(f"Number of scenes: {len(scenes)}")
print(f"Example scenes: {scenes[:5]}")

# Explore a single scene
scene_id = scenes[0]
scene_sounds_dir = os.path.join(SOUNDS_DIR, scene_id)
rir_files = [f for f in os.listdir(scene_sounds_dir) if f.endswith('.wav')]

print(f"\nScene: {scene_id}")
print(f"Number of RIRs: {len(rir_files)}")

# Load an RIR
rir_path = os.path.join(scene_sounds_dir, rir_files[0])
rir, sr = sf.read(rir_path)
print(f"RIR shape: {rir.shape}, Sample rate: {sr} Hz")

# Load metadata
metadata_path = os.path.join(METADATA_DIR, f"{scene_id}.json")
with open(metadata_path, 'r') as f:
    metadata = json.load(f)
print(f"Metadata keys: {metadata.keys()}")
```

### Visualize Sample

```python
# Plot RIR
plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
plt.plot(rir)
plt.title("Room Impulse Response")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot spectrogram
plt.subplot(1, 2, 2)
plt.specgram(rir, Fs=sr, NFFT=1024, noverlap=512)
plt.title("RIR Spectrogram")
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.colorbar(label='Magnitude (dB)')
plt.tight_layout()
plt.savefig("rir_example.png")
plt.show()
```

---

## Step 5: Create a PyTorch Dataset Loader

```python
import torch
from torch.utils.data import Dataset, DataLoader
import os
import json
import soundfile as sf
from PIL import Image
import numpy as np
from typing import Tuple, Dict

class SoundSpacesDataset(Dataset):
    """
    PyTorch Dataset for SoundSpaces
    Returns: (image, impulse_response, metadata)
    """

    def __init__(
        self,
        soundspaces_root: str,
        mp3d_root: str,
        split: str = 'train',  # 'train', 'val', or 'test'
        transform=None,
        max_ir_length: int = 96000,  # 2 seconds at 48kHz
    ):
        self.soundspaces_root = soundspaces_root
        self.mp3d_root = mp3d_root
        self.split = split
        self.transform = transform
        self.max_ir_length = max_ir_length

        self.sounds_dir = os.path.join(soundspaces_root, "data/sounds/mp3d")
        self.metadata_dir = os.path.join(soundspaces_root, "data/metadata/mp3d")

        # Load split file (train/val/test)
        self.samples = self._load_split()

    def _load_split(self):
        """Load the train/val/test split"""
        # SoundSpaces provides split files
        split_file = os.path.join(
            self.soundspaces_root,
            f"data/metadata/mp3d_{self.split}.json"
        )

        if not os.path.exists(split_file):
            # If no split file, create one manually
            # For now, we'll just load all samples
            return self._load_all_samples()

        with open(split_file, 'r') as f:
            split_data = json.load(f)

        return split_data

    def _load_all_samples(self):
        """Load all available samples"""
        samples = []

        scenes = os.listdir(self.sounds_dir)
        for scene_id in scenes:
            scene_sounds_dir = os.path.join(self.sounds_dir, scene_id)
            rir_files = [f for f in os.listdir(scene_sounds_dir) if f.endswith('.wav')]

            for rir_file in rir_files:
                samples.append({
                    'scene_id': scene_id,
                    'rir_file': rir_file,
                    'rir_path': os.path.join(scene_sounds_dir, rir_file)
                })

        return samples

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor, Dict]:
        sample = self.samples[idx]

        # Load impulse response
        rir, sr = sf.read(sample['rir_path'])

        # Pad or truncate to fixed length
        if len(rir) < self.max_ir_length:
            rir = np.pad(rir, (0, self.max_ir_length - len(rir)))
        else:
            rir = rir[:self.max_ir_length]

        # Convert to tensor
        rir_tensor = torch.from_numpy(rir).float()

        # Load corresponding image
        # Extract position from filename (format: point_XXX_receiver_YYY.wav)
        # Get RGB image from Matterport3D at this position
        image = self._load_image(sample)

        if self.transform:
            image = self.transform(image)

        # Metadata
        metadata = {
            'scene_id': sample['scene_id'],
            'rir_file': sample['rir_file'],
            'sample_rate': sr
        }

        return image, rir_tensor, metadata

    def _load_image(self, sample):
        """Load RGB image from Matterport3D"""
        # This is a placeholder - actual implementation depends on
        # how Matterport3D images are organized and accessed

        scene_id = sample['scene_id']

        # SoundSpaces includes camera poses and image extraction utilities
        # For now, return a placeholder
        # You'll need to use the SoundSpaces API to extract images

        # Placeholder: random image
        image = Image.new('RGB', (224, 224), color='gray')

        # TODO: Implement actual image loading using SoundSpaces/Habitat API
        # from soundspaces.utils import get_scene_observation
        # image = get_scene_observation(scene_id, position, rotation)

        return image

# Usage example
if __name__ == "__main__":
    from torchvision import transforms

    # Define transforms
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                           std=[0.229, 0.224, 0.225])
    ])

    # Create dataset
    dataset = SoundSpacesDataset(
        soundspaces_root="./sound-spaces",
        mp3d_root="./data/scene_datasets/mp3d",
        split='train',
        transform=transform
    )

    # Create dataloader
    dataloader = DataLoader(
        dataset,
        batch_size=8,
        shuffle=True,
        num_workers=4
    )

    # Test loading
    for batch_idx, (images, irs, metadata) in enumerate(dataloader):
        print(f"Batch {batch_idx}:")
        print(f"  Images: {images.shape}")
        print(f"  IRs: {irs.shape}")
        print(f"  Metadata: {len(metadata)}")

        if batch_idx == 0:
            break
```

---

## Step 6: Extract Images from Matterport3D

SoundSpaces integrates with **Habitat-Sim** for rendering images from 3D scenes.

### Install Habitat-Sim

```bash
# Install Habitat-Sim (for rendering images)
conda install habitat-sim -c conda-forge -c aihabitat

# Or using pip (may require building from source)
pip install habitat-sim
```

### Render Images at RIR Positions

```python
import habitat_sim
import numpy as np
from PIL import Image

def render_observation(scene_path, position, rotation, image_size=(224, 224)):
    """
    Render RGB observation from Matterport3D scene

    Args:
        scene_path: Path to .glb scene file
        position: [x, y, z] camera position
        rotation: Quaternion [x, y, z, w] or Euler angles
        image_size: Output image size

    Returns:
        RGB image as PIL Image
    """
    # Configure simulator
    backend_cfg = habitat_sim.SimulatorConfiguration()
    backend_cfg.scene_id = scene_path

    # Configure sensors
    sensor_cfg = habitat_sim.CameraSensorSpec()
    sensor_cfg.uuid = "color_sensor"
    sensor_cfg.sensor_type = habitat_sim.SensorType.COLOR
    sensor_cfg.resolution = [image_size[1], image_size[0]]
    sensor_cfg.position = [0.0, 0.0, 0.0]

    agent_cfg = habitat_sim.agent.AgentConfiguration()
    agent_cfg.sensor_specifications = [sensor_cfg]

    cfg = habitat_sim.Configuration(backend_cfg, [agent_cfg])

    # Create simulator
    sim = habitat_sim.Simulator(cfg)

    # Set agent position and rotation
    agent = sim.initialize_agent(0)
    agent_state = habitat_sim.AgentState()
    agent_state.position = np.array(position)
    agent_state.rotation = rotation
    agent.set_state(agent_state)

    # Get observation
    obs = sim.get_sensor_observations()
    rgb = obs["color_sensor"]

    # Convert to PIL Image
    image = Image.fromarray(rgb)

    sim.close()

    return image

# Example usage
scene_path = "./data/scene_datasets/mp3d/1LXtFkjw3qL/1LXtFkjw3qL.glb"
position = [0.0, 1.5, 0.0]  # x, y, z (y is height)
rotation = np.quaternion(1, 0, 0, 0)  # No rotation

image = render_observation(scene_path, position, rotation)
image.save("rendered_view.png")
```

---

## Step 7: Complete Dataset with Image Rendering

```python
class SoundSpacesDatasetComplete(Dataset):
    """
    Complete SoundSpaces dataset with rendered images
    """

    def __init__(
        self,
        soundspaces_root: str,
        mp3d_root: str,
        split: str = 'train',
        transform=None,
        max_ir_length: int = 96000,
        image_size: tuple = (224, 224),
        cache_images: bool = True
    ):
        self.soundspaces_root = soundspaces_root
        self.mp3d_root = mp3d_root
        self.split = split
        self.transform = transform
        self.max_ir_length = max_ir_length
        self.image_size = image_size
        self.cache_images = cache_images

        self.sounds_dir = os.path.join(soundspaces_root, "data/sounds/mp3d")
        self.metadata_dir = os.path.join(soundspaces_root, "data/metadata/mp3d")

        # Load samples with position information
        self.samples = self._load_samples_with_positions()

        # Image cache
        self.image_cache = {} if cache_images else None

    def _load_samples_with_positions(self):
        """Load samples with camera position information"""
        samples = []

        scenes = os.listdir(self.sounds_dir)
        for scene_id in scenes:
            scene_sounds_dir = os.path.join(self.sounds_dir, scene_id)
            metadata_path = os.path.join(self.metadata_dir, f"{scene_id}.json")

            # Load scene metadata
            if os.path.exists(metadata_path):
                with open(metadata_path, 'r') as f:
                    scene_metadata = json.load(f)
            else:
                scene_metadata = {}

            rir_files = [f for f in os.listdir(scene_sounds_dir) if f.endswith('.wav')]

            for rir_file in rir_files:
                # Parse position from filename
                # Format: point_XXX_receiver_YYY.wav or similar
                position = self._parse_position_from_filename(rir_file, scene_metadata)

                samples.append({
                    'scene_id': scene_id,
                    'rir_file': rir_file,
                    'rir_path': os.path.join(scene_sounds_dir, rir_file),
                    'position': position,
                    'scene_path': os.path.join(self.mp3d_root, scene_id, f"{scene_id}.glb")
                })

        return samples

    def _parse_position_from_filename(self, filename, metadata):
        """Extract position from RIR filename"""
        # This depends on SoundSpaces filename format
        # Placeholder implementation
        return {'x': 0.0, 'y': 1.5, 'z': 0.0, 'rotation': [0, 0, 0, 1]}

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx: int):
        sample = self.samples[idx]

        # Load impulse response
        rir, sr = sf.read(sample['rir_path'])
        if len(rir) < self.max_ir_length:
            rir = np.pad(rir, (0, self.max_ir_length - len(rir)))
        else:
            rir = rir[:self.max_ir_length]
        rir_tensor = torch.from_numpy(rir).float()

        # Load or render image
        cache_key = f"{sample['scene_id']}_{sample['rir_file']}"

        if self.cache_images and cache_key in self.image_cache:
            image = self.image_cache[cache_key]
        else:
            image = render_observation(
                sample['scene_path'],
                [sample['position']['x'], sample['position']['y'], sample['position']['z']],
                sample['position']['rotation'],
                self.image_size
            )
            if self.cache_images:
                self.image_cache[cache_key] = image

        if self.transform:
            image = self.transform(image)

        metadata = {
            'scene_id': sample['scene_id'],
            'rir_file': sample['rir_file'],
            'sample_rate': sr
        }

        return image, rir_tensor, metadata
```

---

## Step 8: Quick Start Script

Create a script to verify everything works:

```python
# verify_soundspaces.py

import os
import torch
from torchvision import transforms

def verify_installation():
    """Verify SoundSpaces installation"""
    print("=== Verifying SoundSpaces Installation ===\n")

    # Check directories
    dirs_to_check = [
        "./sound-spaces",
        "./sound-spaces/data/sounds/mp3d",
        "./sound-spaces/data/metadata/mp3d",
        "./data/scene_datasets/mp3d"
    ]

    for dir_path in dirs_to_check:
        exists = os.path.exists(dir_path)
        status = "✓" if exists else "✗"
        print(f"{status} {dir_path}")

    print("\n" + "="*50 + "\n")

    # Count scenes
    sounds_dir = "./sound-spaces/data/sounds/mp3d"
    if os.path.exists(sounds_dir):
        scenes = os.listdir(sounds_dir)
        print(f"Number of scenes found: {len(scenes)}")
        print(f"Example scenes: {scenes[:3]}")
    else:
        print("Sounds directory not found!")
        return False

    print("\n" + "="*50 + "\n")

    # Test dataset loading
    print("Testing dataset loading...")
    try:
        from soundspaces_dataset import SoundSpacesDataset

        transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
        ])

        dataset = SoundSpacesDataset(
            soundspaces_root="./sound-spaces",
            mp3d_root="./data/scene_datasets/mp3d",
            split='train',
            transform=transform
        )

        print(f"✓ Dataset created successfully")
        print(f"  Total samples: {len(dataset)}")

        if len(dataset) > 0:
            image, ir, meta = dataset[0]
            print(f"✓ Sample loaded successfully")
            print(f"  Image shape: {image.shape if isinstance(image, torch.Tensor) else 'N/A'}")
            print(f"  IR shape: {ir.shape}")
            print(f"  Metadata: {meta}")

    except Exception as e:
        print(f"✗ Error loading dataset: {e}")
        return False

    print("\n" + "="*50 + "\n")
    print("✓ Verification complete!")
    return True

if __name__ == "__main__":
    verify_installation()
```

---

## Next Steps

Once you have SoundSpaces set up:

1. **Explore the data**: Run visualization scripts to understand RIR characteristics
2. **Train a baseline model**: Start with a simple ResNet18 → GRU architecture
3. **Evaluate**: Test on validation set, check acoustic metrics (RT60, etc.)
4. **Fine-tune on RAF**: Once baseline works, add real data for quality boost

---

## Troubleshooting

### Issue: Matterport3D access denied
**Solution**: Make sure you've completed the academic license agreement. Contact Matterport3D support if needed.

### Issue: Habitat-Sim installation fails
**Solution**:
```bash
# Try conda installation
conda create -n soundspaces python=3.8
conda activate soundspaces
conda install habitat-sim -c conda-forge -c aihabitat
```

### Issue: Out of memory when caching images
**Solution**: Set `cache_images=False` in dataset initialization, or render images offline and save to disk.

### Issue: RIR files not found
**Solution**: Verify download completed successfully. Check file permissions.

---

## Resources

- **SoundSpaces GitHub**: https://github.com/facebookresearch/sound-spaces
- **SoundSpaces Paper**: https://arxiv.org/abs/1912.11474
- **Habitat-Sim**: https://aihabitat.org/
- **Matterport3D**: https://niessner.github.io/Matterport/

---

## Summary

You now have:
- ✅ Installation instructions
- ✅ Dataset download guide
- ✅ PyTorch dataset loader
- ✅ Image rendering setup
- ✅ Verification script

**Estimated time to get running**: 1-3 days (depending on download speeds and Matterport3D approval)

Good luck! 🎵
