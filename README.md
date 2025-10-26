# pic2IR-VST: Image to Impulse Response VST Plugin

A VST plugin that generates realistic room impulse responses (IRs) from images of acoustic spaces.

## Project Status

🚀 **Phase: Dataset Setup - SoundSpaces**

Currently setting up the SoundSpaces dataset (55K samples from 82 real scanned environments) for initial training.

---

## 🚀 Quick Start - What To Do Right Now!

**👉 See [docs/DATASET_OPTIONS.md](docs/DATASET_OPTIONS.md) to choose your dataset!**
**👉 See [docs/NEXT_STEPS.md](docs/NEXT_STEPS.md) for detailed action items!**

### Option 1: Quick Start with Replica (NO approval needed!)

```bash
# 1. Setup environment (< 1 min with uv!)
uv venv && source .venv/bin/activate
uv pip install torch torchvision matplotlib soundfile opencv-python

# 2. Download Replica data (1-3 hours, ~91 GB)
scripts/download_replica_data.sh

# 3. Explore and start training immediately!
python explore_soundspaces_data.py
```

**Pros**: Start today, no waiting for approval!
**Cons**: Only 18 scenes vs 85 in Matterport3D

### Option 2: Maximum Performance with Matterport3D (requires approval)

```bash
# 1. Setup environment (< 1 min with uv!)
uv venv && source .venv/bin/activate
uv pip install torch torchvision matplotlib soundfile opencv-python

# 2. Register for Matterport3D (5 min, then wait 1-2 days)
# Go to: https://niessner.github.io/Matterport/

# 3. While waiting: Download SoundSpaces audio (2-6 hours, ~682 GB)
scripts/download_soundspaces_data.sh

# 4. After approval: Download Matterport3D scenes
# See docs/MATTERPORT3D_DOWNLOAD_GUIDE.md

# 5. Explore the data
python explore_soundspaces_data.py
```

**Pros**: Most training samples (~55K), best variety
**Cons**: Requires 1-2 day wait for approval

### Recommended: Use BOTH!
Start with Replica today, add Matterport3D later for best results.

**Read [DATASET_OPTIONS.md](DATASET_OPTIONS.md) for complete comparison!**

---

## Full Setup Guide

### 1. Run Setup Script

```bash
./setup_soundspaces.sh
```

This will:
- Create virtual environment
- Install dependencies
- Clone SoundSpaces repository

### 2. Get Dataset Access

**Matterport3D** (required for images):
1. Register at: https://niessner.github.io/Matterport/
2. Fill out academic Terms of Use
3. Wait for approval (1-2 days)
4. After approval, download **ONLY "habitat" task files** (~10-50 GB, NOT full 1TB+ dataset!)
   - See **[MATTERPORT3D_DOWNLOAD_GUIDE.md](MATTERPORT3D_DOWNLOAD_GUIDE.md)** for exact steps
   - Use: `python2 download_mp.py --task habitat -o ./data/scene_datasets/mp3d`

**SoundSpaces Audio** (IRs):
```bash
cd sound-spaces
wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds.tar.xz
tar -xvf sounds.tar.xz
wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata.tar.xz
tar -xvf metadata.tar.xz
```

### 3. Verify Installation

```bash
source venv_soundspaces/bin/activate
python verify_soundspaces.py
```

---

## Documentation

### Getting Started
- **[CLAUDE.md](CLAUDE.md)**: 💻 **FOR DEVELOPERS!** Development guide for working with this codebase
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)**: 📁 Project organization and file layout
- **[docs/NEXT_STEPS.md](docs/NEXT_STEPS.md)**: 🚀 **START HERE!** Immediate action items you can do now
- **[docs/DATASET_OPTIONS.md](docs/DATASET_OPTIONS.md)**: 📊 **CHOOSE YOUR DATASET!** Replica vs Matterport3D comparison

### Dataset Setup
- **[docs/GETTING_STARTED_SOUNDSPACES.md](docs/GETTING_STARTED_SOUNDSPACES.md)**: Detailed SoundSpaces setup guide
- **[docs/MATTERPORT3D_DOWNLOAD_GUIDE.md](docs/MATTERPORT3D_DOWNLOAD_GUIDE.md)**: 📥 Exact Matterport3D files to download
- **[docs/DATASETS.md](docs/DATASETS.md)**: Complete dataset catalog and comparison

### Pilot Testing
- **[docs/PILOT_RESULTS_REPORT.md](docs/PILOT_RESULTS_REPORT.md)**: ✅ Pilot test results and analysis
- **[docs/PILOT_README.md](docs/PILOT_README.md)**: Pilot usage guide
- **[docs/PILOT_SETUP_COMPLETE.md](docs/PILOT_SETUP_COMPLETE.md)**: Pilot quick start

### Licensing
- **[docs/LICENSE_INFO.md](docs/LICENSE_INFO.md)**: 🎉 Comprehensive licensing guide (including VST3 MIT license!)
- **[docs/VST3_MIT_LICENSE_UPDATE.md](docs/VST3_MIT_LICENSE_UPDATE.md)**: VST3 license change announcement

---

## Project Roadmap

### Phase 1: Dataset Setup ✅ (Current)
- [x] Research available datasets
- [x] Choose SoundSpaces as starting point
- [ ] Download and verify SoundSpaces data
- [ ] Implement PyTorch dataset loader

### Phase 2: Baseline Model (Week 2-4)
- [ ] Implement ResNet18 + GRU architecture
- [ ] Train on SoundSpaces (55K samples)
- [ ] Evaluate on validation set
- [ ] Benchmark acoustic metrics (RT60, clarity, etc.)

### Phase 3: Quality Improvement (Week 5-6)
- [ ] Fine-tune on Real Acoustic Fields (real IRs)
- [ ] Add depth estimation module
- [ ] Implement material-aware features

### Phase 4: VST Plugin (Week 7-10)
- [ ] Set up JUCE project
- [ ] Integrate RTNeural for inference
- [ ] Implement real-time convolution reverb
- [ ] Build UI for image loading and controls

### Phase 5: Polish & Release (Week 11-12)
- [ ] Optimize for real-time performance
- [ ] Add presets and examples
- [ ] Documentation and demos
- [ ] Beta testing

---

## Dataset Strategy

**Primary**: SoundSpaces (55K ready-to-use samples)
- 82 real scanned residential environments
- Simulated IRs validated against real measurements
- No rendering needed - images included!

**Fine-tuning**: Real Acoustic Fields (86K real IRs)
- Highest quality real measurements
- 1 room with dense spatial sampling

**Augmentation**: GWA (2M+ IRs from 6.8K rooms)
- Maximum diversity for pre-training
- Requires rendering images from 3D meshes

---

## Technical Approach

### Recommended: Hybrid Physical + Neural Model

```
Image → Depth Estimation → Room Geometry
     ↓
Image → CNN Encoder → Material Features
     ↓
Geometry + Materials → Physical Sim (early reflections)
     ↓
Neural Network → Late Reverb (realistic diffusion)
     ↓
Complete Impulse Response
```

**Why this approach**:
- Physics ensures acoustic plausibility
- Neural network captures realistic materials and diffusion
- Best balance of quality, control, and real-time feasibility

---

## Model Architecture (Baseline)

**Encoder**: ResNet18 (pretrained on ImageNet)
- Input: 224x224 RGB image
- Output: 512-dim latent vector

**Decoder**: GRU (hidden size 32)
- Input: Latent vector + time embedding
- Output: Impulse response samples
- Generate in chunks (early 0-100ms + late 100ms-2s)

**Target**: Real-time capable on CPU
- Model size: <1M parameters
- Inference time: 50-100ms per IR generation
- Convolution reverb: 1-5ms latency per audio buffer

---

## Requirements

### Software
- Python 3.8+
- PyTorch 2.0+
- **VST3 SDK 3.8.0+** (MIT License!) or JUCE 7.x
- CMake 3.15+
- C++17 compiler

### Hardware (Training)
- GPU: NVIDIA GPU with 8GB+ VRAM (recommended)
- RAM: 16GB+
- Storage: 100GB+ for datasets

### Hardware (Runtime/VST)
- CPU: Modern x86-64 processor
- RAM: 512MB+
- Disk: 50MB for plugin + models

---

## 🎉 Great News: VST3 is Now MIT Licensed!

**As of October 20, 2025**, Steinberg released VST3 SDK 3.8.0 under the **MIT License**!

**What this means for pic2IR-VST**:
- ✅ No need to contact Steinberg for permission
- ✅ Can be used in commercial products
- ✅ No requirement to open-source your plugin code
- ✅ Fully permissive licensing - mix with other open source code freely
- ✅ Previous GPL/proprietary dual-licensing is gone

This is a **major improvement** from the old licensing model and removes all licensing barriers for VST plugin development!

---

## License

### Plugin Code
TBD (you can choose MIT, GPL, proprietary, or any license you prefer!)

### Dependencies & Datasets

**VST3 SDK**: MIT License (as of v3.8.0, Oct 2025) ✅
- GitHub: https://github.com/steinbergmedia/vst3sdk
- Fully permissive for commercial and open-source use

**JUCE Framework** (if used): Dual license
- GPL v3 (free for open-source projects)
- Commercial license (required for closed-source commercial products)
- See: https://juce.com/juce-7-licence/

**RTNeural**: MIT License ✅
- GitHub: https://github.com/jatinchowdhury18/RTNeural

**Training Datasets**:
- **SoundSpaces**: Facebook AI Research license + Matterport3D academic license required
- **RAF (Real Acoustic Fields)**: Meta AI Research license
- **GWA**: Academic/research use, 3D-FRONT license required
- **pyroomacoustics**: MIT License ✅

**Note**: Dataset licenses typically permit academic/research use. For commercial deployment of a trained model, verify dataset license terms or train on your own data.

### Recommended Approach for Maximum Freedom

Use **VST3 SDK directly** (MIT) + **RTNeural** (MIT) + **pyroomacoustics** (MIT) for training = fully permissive stack!

If using JUCE for GUI/utilities, consider the commercial license for closed-source products, or keep it GPL-compatible.

---

## Contributing

This is a research/personal project. Feel free to fork and adapt!

---

## References

### Key Papers
1. **Image2Reverb** (Singh et al., ICCV 2021) - arXiv:2103.14201
2. **Real Acoustic Fields** (Chen et al., CVPR 2024) - arXiv:2403.18821
3. **SoundSpaces** (Chen et al., ECCV 2020)
4. **GWA Dataset** (Tang et al., SIGGRAPH 2022) - arXiv:2204.01787
5. **FAST-RIR** (Ratnarajah et al.) - arXiv:2110.04057

### Tools
- pyroomacoustics: https://github.com/LCAV/pyroomacoustics
- RTNeural: https://github.com/jatinchowdhury18/RTNeural
- JUCE: https://github.com/juce-framework/JUCE
- SoundSpaces: https://github.com/facebookresearch/sound-spaces

---

## Contact

Project by ak

Started: October 2025

---

**Current Status**: Setting up SoundSpaces dataset and preparing for baseline model training.

Next step: Complete SoundSpaces download and verify data integrity.
