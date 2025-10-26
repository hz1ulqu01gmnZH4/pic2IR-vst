# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**pic2IR-VST** is a VST plugin that generates realistic room impulse responses (IRs) from images of acoustic spaces using deep learning. The project is currently in the **dataset preparation phase** using SoundSpaces (55K audio-visual samples from 82 real scanned environments).

**Current Status**: Dataset setup and baseline model development. Not yet at VST implementation stage.

## Development Commands

### Environment Setup

```bash
# Quick setup with uv (recommended - fast!)
uv venv && source .venv/bin/activate
uv pip install torch torchvision matplotlib soundfile opencv-python

# Or use setup script
scripts/setup_pilot_uv.sh
source .venv/bin/activate

# Or full SoundSpaces setup (older approach)
scripts/setup_soundspaces.sh
source venv_soundspaces/bin/activate
```

### Dataset Operations

```bash
# Download SoundSpaces audio data (Replica - no approval needed)
scripts/download_replica_data.sh

# Download SoundSpaces audio data (Matterport3D - requires approval)
scripts/download_soundspaces_data.sh

# Explore downloaded dataset
python explore_soundspaces_data.py
```

### Training

```bash
# Train baseline model (ResNet18 + GRU)
python train_baseline_model.py \
  --soundspaces-root ./sound-spaces \
  --mp3d-root ./data/scene_datasets/mp3d \
  --batch-size 8 \
  --epochs 50 \
  --lr 1e-4

# Training with custom parameters
python train_baseline_model.py \
  --ir-length 96000 \
  --latent-dim 512 \
  --hidden-dim 32 \
  --num-layers 2 \
  --output-dir ./models
```

### Testing and Validation

Currently no formal test suite. Validation is done during training via the validation split.

## High-Level Architecture

### Project Structure

```
pic2IR-vst/
├── train_baseline_model.py    # Main training script with Image2IRModel
├── explore_soundspaces_data.py # Dataset exploration and visualization
├── setup_soundspaces.sh        # Environment setup script
├── download_soundspaces_data.sh # Matterport3D data download
├── download_replica_data.sh    # Replica data download (no approval)
├── data/
│   ├── soundspaces/            # SoundSpaces audio data
│   └── scene_datasets/mp3d/    # Matterport3D scene meshes
├── sound-spaces/               # SoundSpaces repo (cloned)
│   ├── data/sounds/mp3d/       # RIR files organized by scene
│   └── data/metadata/mp3d/     # Scene metadata
├── models/                     # Saved model checkpoints
└── outputs/                    # Generated outputs (visualizations, etc.)
```

### Model Architecture (train_baseline_model.py)

The baseline model uses a two-stage approach:

1. **Encoder (ResNet18)**:
   - Input: RGB image (3 × 224 × 224)
   - Pretrained on ImageNet
   - Output: 512-dim feature vector
   - Further reduced to `latent_dim` (default 512)

2. **Decoder (GRU)**:
   - Input: Latent vector repeated for each chunk
   - Architecture: Multi-layer GRU (default 2 layers, hidden_dim=32)
   - Generates IR in chunks of 1024 samples
   - Output: Full impulse response (default 96000 samples = 2s at 48kHz)

**Key Insight**: IR is generated once when image is loaded (not per audio sample), then real-time convolution reverb processes audio.

### Dataset Loading (SoundSpacesDataset in train_baseline_model.py)

**Current Status**: Placeholder implementation that returns dummy data.

**TODO**: Implement full dataset loader following GETTING_STARTED_SOUNDSPACES.md

Expected structure:
- Load RIR .wav files from `sound-spaces/data/sounds/mp3d/{scene_id}/`
- Load metadata from `sound-spaces/data/metadata/mp3d/{scene_id}.json`
- Render images from Matterport3D scenes using Habitat-Sim
- Return: (image_tensor, ir_tensor, metadata_dict)

### Data Pipeline

```
Matterport3D Scenes (.glb meshes)
         ↓
   Habitat-Sim (rendering)
         ↓
   RGB Images (224×224)
         ↓                    SoundSpaces Audio
   Image Encoder (ResNet18) ← RIRs (.wav files)
         ↓                           ↓
   Latent Vector             Ground Truth IR
         ↓                           ↓
   GRU Decoder  ────────────→  Training Loss (MSE)
         ↓
   Generated IR
```

## Important Context

### Dataset Choice: Two Options Available

**Option 1: Replica** (recommended to start):
- 18 high-quality scenes
- NO approval needed
- Can start immediately
- Download: `./download_replica_data.sh`

**Option 2: Matterport3D** (better for final model):
- 82 real scanned environments (~55K total samples)
- Requires academic registration (1-2 day wait)
- Better variety and scale
- Register at: https://niessner.github.io/Matterport/
- See MATTERPORT3D_DOWNLOAD_GUIDE.md for exact files to download

**Recommendation**: Start with Replica to begin development, add Matterport3D later for production model.

### Critical Implementation Details

1. **Dataset Loader is NOT Implemented Yet**
   - Current `SoundSpacesDataset` in `train_baseline_model.py` is a placeholder
   - Returns dummy random data
   - Must implement actual loading from sound-spaces directory
   - See GETTING_STARTED_SOUNDSPACES.md lines 185-349 for reference implementation

2. **Image Rendering Requires Habitat-Sim**
   - SoundSpaces only provides RIR audio files
   - Images must be rendered from Matterport3D .glb meshes
   - Requires Habitat-Sim: `conda install habitat-sim -c conda-forge -c aihabitat`
   - See GETTING_STARTED_SOUNDSPACES.md lines 356-432 for rendering code

3. **IR Generation Happens at Image Load Time**
   - Model generates IR once when image is loaded (50-100ms)
   - IR is then used for real-time convolution reverb (1-5ms per buffer)
   - NOT generated per audio sample (would be too slow)

### VST Development (Future Phase)

**Current Status**: Not started yet. Focus is on training the model first.

When ready for VST implementation:
- Use VST3 SDK 3.8.0+ (MIT License as of Oct 2025!)
- Framework options: JUCE 7.x or VST3 SDK directly
- Neural inference: RTNeural (C++, header-only, MIT)
- See original research notes in docs/ or git history for detailed VST approach

### Training Dataset Statistics

From SoundSpaces:
- Total samples: 55,000 (Matterport3D) or ~10,000 (Replica)
- Split: ~90% train, ~5% val, ~5% test
- Sample rate: 48 kHz
- IR duration: 2 seconds (96,000 samples)
- Scene types: Living rooms, bedrooms, kitchens, bathrooms, hallways

### Common Development Workflow

1. **First Time Setup**:
   ```bash
   ./setup_soundspaces.sh
   source venv_soundspaces/bin/activate
   ./download_replica_data.sh  # Start here (no wait)
   python explore_soundspaces_data.py
   ```

2. **Implement Dataset Loader**:
   - Modify `SoundSpacesDataset` class in `train_baseline_model.py`
   - Reference implementation in GETTING_STARTED_SOUNDSPACES.md
   - Test with small batch before full training

3. **Training**:
   ```bash
   python train_baseline_model.py --batch-size 8 --epochs 50
   ```
   Monitor: Training loss, validation loss, model checkpoints in `./models/`

4. **After Matterport3D Approval**:
   - Download scenes: Use download script from approval email
   - ONLY download "habitat" task files (~10-50 GB, NOT full 1TB+)
   - Run: `python2 download_mp.py --task habitat -o ./data/scene_datasets/mp3d`

### Key Dependencies

**Python Packages** (installed via setup_soundspaces.sh):
- PyTorch + torchvision + torchaudio
- numpy, scipy, matplotlib
- soundfile, librosa
- pillow, opencv-python
- h5py, tqdm
- SoundSpaces (cloned from GitHub)

**External Requirements**:
- Habitat-Sim (for rendering images from 3D scenes)
- Matterport3D scenes or Replica scenes (3D meshes)

### Performance Targets

**Model**:
- Parameters: <1M for real-time CPU inference
- Inference time: 50-100ms per IR generation
- Model size: <5 MB

**Training**:
- GPU recommended: 8GB+ VRAM
- RAM: 16GB+
- Storage: 100GB+ for datasets

**VST Runtime** (future):
- IR generation: 50-100ms on image load
- Convolution reverb: 1-5ms per audio buffer
- Total plugin memory: <20 MB

## Critical Files to Understand

1. **train_baseline_model.py**: Core model architecture and training loop
   - Image2IRModel class: ResNet18 encoder + GRU decoder
   - Training and validation functions
   - Currently uses placeholder dataset

2. **explore_soundspaces_data.py**: Dataset verification and analysis
   - Checks if SoundSpaces is properly downloaded
   - Visualizes RIR characteristics (time domain, frequency, RT60)
   - Calculates dataset statistics

3. **GETTING_STARTED_SOUNDSPACES.md**: Detailed dataset setup guide
   - Complete dataset loader implementation
   - Habitat-Sim image rendering code
   - Critical reference for implementing real data loading

4. **README.md**: User-facing documentation
   - Quick start instructions
   - Dataset options (Replica vs Matterport3D)
   - Project roadmap

5. **NEXT_STEPS.md**: Immediate action items
   - Step-by-step setup instructions
   - Timeline for dataset acquisition
   - Troubleshooting tips

## Tips for Development

### When Working on Dataset Loading

- Start by implementing `_load_all_samples()` method to enumerate RIR files
- Test image rendering separately before integrating with dataset
- Use small subset for initial testing (e.g., one scene)
- Cache rendered images to disk to avoid re-rendering

### When Working on Training

- Start with small batch size (4-8) due to large IR length
- Monitor both MSE loss and perceptual metrics (RT60, clarity)
- Save checkpoints frequently (model is quick to overfit)
- Use mixed precision training for memory efficiency

### When Debugging

- Use `explore_soundspaces_data.py` to verify data integrity
- Check IR visualizations for anomalies
- Verify sample rate consistency (should be 48kHz)
- Ensure images and IRs are properly aligned in dataset

## Licensing Notes

- **VST3 SDK**: MIT License (as of v3.8.0, Oct 2025) - fully permissive!
- **SoundSpaces**: Facebook AI Research license (research/academic use)
- **Matterport3D**: Academic license required (register at niessner.github.io/Matterport/)
- **Replica**: Facebook AI Research license (no registration, research use)
- **RTNeural**: MIT License
- **pyroomacoustics**: MIT License

For commercial deployment, verify dataset licenses or train on own data.

## Related Documentation

- **DATASET_OPTIONS.md**: Comparison of Replica vs Matterport3D
- **DATASETS.md**: Complete catalog of available acoustic datasets
- **LICENSE_INFO.md**: Comprehensive licensing guide
- **MATTERPORT3D_DOWNLOAD_GUIDE.md**: Exact download instructions for Matterport3D
- **VST3_MIT_LICENSE_UPDATE.md**: VST3 license change announcement

## Research Background

See git history or project docs for detailed research on:
- Image2Reverb (ICCV 2021) - original inspiration
- Hybrid physical + neural approaches
- Real-time inference libraries (RTNeural, ANIRA)
- Alternative datasets (GWA, Real Acoustic Fields)

The current implementation focuses on the lightweight neural approach (Approach 1) as the baseline, with plans to add physical modeling later.
