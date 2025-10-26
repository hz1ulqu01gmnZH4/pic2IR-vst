# Datasets for Image-to-Impulse Response Research

This document summarizes available datasets for training and evaluating image-to-impulse response (IR) generation models.

---

## Datasets WITH Images + Impulse Responses

### 1. Real Acoustic Fields (RAF) ⭐ BEST for Direct Training

**Description**: High-density real-world acoustic measurements paired with multi-view images.

**Contents**:
- **Impulse Responses**: ~86,000 RIRs
  - Empty room: 47K RIRs
  - Furnished room: 39K RIRs
- **Images**: ~11,400 multi-view RGB images
  - Empty room: 8,030 images
  - Furnished room: 3,388 images
- **6DoF Poses**: Precise tracking for sources and receivers
- **Spatial Density**: 372 samples/m³ (extremely high resolution)

**Coverage**:
- 1 physical room in 2 configurations (empty + furnished)
- Large room with soft material walls (absorptive)
- Smaller room with concrete walls (reverberant)

**Format**:
- RIRs: WAV files
- Images: RGB images with camera poses
- Visual data integrated with nerfstudio

**Download**:
- **GitHub**: https://github.com/facebookresearch/real-acoustic-fields
- **Project Page**: https://facebookresearch.github.io/real-acoustic-fields/
- **Storage**: AWS S3 (use AWS CLI to download)

**Citation**:
```bibtex
@inproceedings{chen2024realacousticfields,
  title={Real Acoustic Fields: An Audio-Visual Room Acoustics Dataset and Benchmark},
  author={Chen, Ziyang and others},
  booktitle={CVPR},
  year={2024}
}
```

**Paper**: arXiv:2403.18821

**Pros**:
- Real-world data (not synthetic)
- Very high spatial density
- Multi-view images with precise poses
- Two room configurations (empty vs furnished)
- High-quality measurements

**Cons**:
- Limited to 1 room (low acoustic diversity)
- May not generalize to diverse room types
- Large download size

**Use Case**:
- Primary training dataset for real-world paired image-IR learning
- Benchmark for spatial audio rendering
- Validation of synthetic data approaches

---

### 2. SoundSpaces ⭐ Large-Scale Synthetic

**Description**: Audio-visual dataset with simulated RIRs paired with real scanned environment images.

**Contents**:
- **Impulse Responses**: ~55,000 simulated RIRs
  - Training: 49,430 samples
  - Validation: 2,700 samples
  - Test: 2,600 samples
- **Visual Data**: RGB-D images from Matterport3D
- **3D Environments**: 82 real scanned residential spaces
- **Audio Source**: LibriSpeech clean speech convolved with simulated RIRs

**Scene Sources**:
- Based on Matterport3D dataset (real 3D scanned homes)
- Diverse residential interiors: living rooms, bedrooms, kitchens, bathrooms
- Full 3D mesh reconstructions available
- Some material information from scans

**Simulation Quality**:
- Geometric acoustic simulation (ray-tracing based)
- Models direct sound, early reflections, late reverberation
- Material and air absorption properties
- Validated against real-world measurements

**Download**:
- **GitHub**: https://github.com/facebookresearch/sound-spaces
- **Matterport3D**: https://niessner.github.io/Matterport/ (requires academic license)
- **LibriSpeech**: https://www.openslr.org/12/

**Citation**:
```bibtex
@inproceedings{chen2020soundspaces,
  title={SoundSpaces: Audio-Visual Navigation in 3D Environments},
  author={Chen, Changan and Majumder, Sagnik and Al-Halah, Ziad and Gao, Ruohan and Ramakrishnan, Santhosh K and Grauman, Kristen},
  booktitle={ECCV},
  year={2020}
}
```

**Paper**: ECCV 2020

**Pros**:
- Large scale (55K paired samples)
- Real scanned environments (visuals are real)
- 82 diverse residential spaces
- Ready-to-use paired image + IR data
- Well-documented and maintained
- Used by multiple research projects (AV-RIR, NeRAF, etc.)

**Cons**:
- RIRs are **simulated**, not measured
- Matterport3D requires academic license/registration
- Limited to indoor residential spaces
- Simulation may miss some acoustic nuances

**Use Case**:
- Large-scale training on diverse real environments
- Audio-visual navigation and embodied AI
- Pre-training before fine-tuning on real IRs
- Benchmark for audio-visual methods

**Note**: This dataset is used by the AV-RIR method (CVPR 2024), which is a neural network approach for RIR estimation, not a dataset itself.

---

## Synthetic Datasets (3D Meshes + IRs)

These datasets provide 3D meshes with impulse responses. You need to render images yourself from the meshes.

### 3. GWA: Geometric-Wave Acoustic Dataset ⭐⭐ MASSIVE SCALE

**Description**: Large-scale synthetic dataset with high-quality IRs from professionally designed houses.

**Contents**:
- **Impulse Responses**: 2+ million high-quality IRs
- **3D Scenes**: 6,800+ diverse house designs
- **3D Meshes**: Semantically labeled (walls, floor, ceiling, furniture, etc.)
- **Materials**: Automatic semantic material assignment
- **Simulation**: Hybrid ray-tracing + wave solver (accurate low & high frequencies)

**Scene Sources**:
- Based on 3D-FRONT dataset (professional interior designs)
- Diverse room types: bedrooms, living rooms, kitchens, studios, etc.
- Various sizes and layouts

**Material Assignment**:
- Novel semantic matching using sentence transformer
- Maps surface types to realistic acoustic properties
- Frequency-dependent absorption coefficients

**Simulation Quality**:
- Geometric ray-tracing for high frequencies
- FDTD (Finite-Difference Time-Domain) wave solver for low frequencies
- Calibrated against real-world recordings

**Download**:
- **Website**: https://gamma.umd.edu/pro/sound/gwa/
- **GitHub**: https://github.com/GAMMA-UMD/GWA
- **3D Meshes**: Requires 3D-FRONT dataset license

**Citation**:
```bibtex
@inproceedings{tang2022gwa,
  title={GWA: A Large High-Quality Acoustic Dataset for Audio Processing},
  author={Tang, Zhenyu and Aralikatti, Rohith and Ratnarajah, Anton and Manocha, Dinesh},
  booktitle={SIGGRAPH},
  year={2022}
}
```

**Paper**: arXiv:2204.01787

**Pros**:
- HUGE scale (2M+ IRs, 6.8K+ rooms)
- Semantic material labels
- High-quality wave-based simulation
- Professionally designed interiors
- Very diverse acoustic environments

**Cons**:
- Need to render images yourself (from 3D meshes)
- Requires Blender or similar 3D software
- 3D-FRONT license agreement required
- Synthetic (not real-world)

**Use Case**:
- Primary source for diverse training data
- Material-aware acoustic modeling
- Large-scale pre-training

**How to Use**:
1. Download GWA dataset (IRs + mesh metadata)
2. Download 3D-FRONT meshes
3. Use Blender Python API to render images from mesh
4. Pair rendered images with provided IRs
5. Train model on massive diverse dataset

---

### 4. MESH2IR Dataset

**Description**: Mesh-based neural network dataset for complex 3D indoor scenes.

**Contents**:
- 3D mesh scenes (complex indoor environments)
- Generated impulse responses
- Mesh metadata and acoustic properties

**Method**:
- Neural network generates IRs from 3D mesh input
- Constant generation speed regardless of scene complexity

**Download**:
- **GitHub**: https://github.com/anton-jeran/MESH2IR

**Citation**:
```bibtex
@inproceedings{ratnarajah2022mesh2ir,
  title={MESH2IR: Neural Acoustic Impulse Response Generator for Complex 3D Scenes},
  author={Ratnarajah, Anton and others},
  booktitle={ACM Multimedia},
  year={2022}
}
```

**Paper**: ACM MM 2022

**Pros**:
- Handles complex scene geometry
- Neural approach (fast generation)
- Code available for replication

**Cons**:
- Need to render images from meshes
- May require implementation effort

**Use Case**:
- Complex scene acoustic modeling
- Mesh-based approaches
- Baseline comparison

---

## IR-Only Datasets (No Systematic Image Pairing)

### 5. OpenAIR - Open Acoustic Impulse Response Library

**Description**: Real-world impulse responses from acoustically interesting spaces worldwide.

**Contents**:
- 100+ high-quality real impulse responses
- Famous locations: concert halls, cathedrals, churches, theaters
- Unique spaces: tunnels, stairwells, crypts, outdoor spaces
- Various recording configurations (mono, stereo, B-format, ambisonic)

**Spaces Include**:
- York Minster Cathedral
- St Andrew's Church
- Maes Howe (ancient tomb)
- Hamilton Mausoleum
- Elveden Hall
- University studios and classrooms
- Outdoor locations

**Images**:
- Some documentation photos available on website
- Not systematically paired with IRs
- Would require manual collection/matching

**Format**:
- WAV files (various formats)
- Metadata (room dimensions, RT60, etc.)
- Some photos and descriptions

**Download**:
- **Website**: https://www.openair.hosted.york.ac.uk/
- Free download, Creative Commons license

**Citation**:
```bibtex
@misc{openair,
  title={OpenAIR: The Open Acoustic Impulse Response Library},
  author={Damian T. Murphy and Aglaia Foteinou},
  institution={University of York},
  year={2010-present}
}
```

**Pros**:
- Real-world, high-quality recordings
- Famous/iconic acoustic spaces
- Well-documented
- Free and open
- Good for fine-tuning on real spaces

**Cons**:
- Limited number (100+, not 1000s)
- Images not systematically paired
- Would need to collect/photograph spaces manually
- Some spaces inaccessible (e.g., historical sites)

**Use Case**:
- Fine-tuning on real-world spaces
- Testing on famous acoustic environments
- Reference for realistic reverb characteristics
- Validation dataset

---

### 6. dEchorate: Calibrated Room Impulse Response Database

**Description**: Precisely calibrated multichannel RIRs with detailed 3D annotations.

**Contents**:
- Multichannel RIRs
- Early echo timing annotations
- 3D positions: microphones, real sources, image sources
- Multiple wall configurations in controlled room
- Cuboid room with varying absorption

**Special Features**:
- Calibrated measurements
- Image source positions annotated
- Multiple room configurations
- Benchmark for echo-aware processing

**Format**:
- Multichannel WAV files
- JSON metadata with 3D positions
- Echo timing annotations

**Download**:
- Paper: arXiv:2104.13168
- Associated software utilities available

**Citation**:
```bibtex
@article{dicarlo2021dechorate,
  title={dEchorate: a Calibrated Room Impulse Response Database for Echo-aware Signal Processing},
  author={Di Carlo, Diego and others},
  journal={EURASIP Journal on Audio, Speech, and Music Processing},
  year={2021}
}
```

**Pros**:
- Extremely precise measurements
- Image source annotations (rare!)
- Good for physical modeling validation
- Multiple room configurations

**Cons**:
- Controlled lab environment (limited diversity)
- No images
- Small scale

**Use Case**:
- Validating physical models (ISM)
- Echo detection/labeling research
- Room geometry estimation
- Microphone calibration

---

### 7. BUT ReverbDB (Brno University of Technology)

**Description**: Real-world RIR database from various environments.

**Contents**:
- Real impulse responses
- Various room types and sizes
- Multiple recording configurations

**Download**:
- Available via BUT (check university repository)

**Use Case**:
- Real-world benchmarking
- ASR (Automatic Speech Recognition) evaluation

---

### 8. AIR (Aachen Impulse Response) Database

**Description**: Measured room impulse responses from various rooms.

**Contents**:
- Real RIR measurements
- Office, meeting room, lecture hall, etc.
- Multiple source-receiver positions

**Download**:
- **OpenSLR**: https://www.openslr.org/20/

**Citation**:
- Marco Jeub, et al., "Aachen Impulse Response Database"

**Use Case**:
- Speech enhancement
- Distant speech recognition
- Real-world validation

---

### 9. MeshRIR: Room Impulse Responses on Meshed Grid Points

**Description**: High spatial resolution IR measurements on fine grid.

**Contents**:
- IRs measured on finely discretized spatial grid
- Two subdatasets:
  - 3D cuboidal region from single source
  - 2D square region from 32-source array
- High spatial resolution

**Format**:
- WAV files
- Grid position metadata

**Download**:
- **Website**: https://sh01k.github.io/MeshRIR/
- Code samples available

**Citation**:
```bibtex
@article{koyama2021meshrir,
  title={MeshRIR: A Dataset of Room Impulse Responses on Meshed Grid Points},
  author={Koyama, Shoichi and others},
  journal={arXiv preprint arXiv:2106.10801},
  year={2021}
}
```

**Paper**: arXiv:2106.10801

**Pros**:
- Very high spatial resolution
- Good for sound field analysis/synthesis
- Multiple source configurations

**Cons**:
- No images
- Limited room diversity

**Use Case**:
- Sound field interpolation research
- Spatial audio methods evaluation

---

### 10. RIR-Mega: Large-Scale Simulated Dataset

**Description**: Massive simulated RIR dataset for machine learning.

**Contents**:
- 36,000 training samples
- 4,000 validation samples
- Diverse simulated acoustic environments

**Features**:
- Lightweight time and spectral features
- Random Forest baseline achieves MAE ~0.022s for RT60 estimation

**Paper**: arXiv:2510.18917

**Use Case**:
- Large-scale ML training
- Acoustic parameter estimation

---

## Dataset Comparison Table

| Dataset | Images | IRs | Rooms | Diversity | Materials | Real/Synth | Download |
|---------|--------|-----|-------|-----------|-----------|------------|----------|
| **RAF** | ✅ 11.4K | ✅ 86K | 1 | ⭐ Low | Implicit | Real IRs + Real Images | AWS S3 |
| **SoundSpaces** | ✅ RGB-D | ✅ 55K | 82 | ⭐⭐⭐⭐ High | From scans | Simulated IRs + Real Images | GitHub |
| **GWA** | ⚠️ Meshes | ✅ 2M+ | 6,800+ | ⭐⭐⭐⭐⭐ Very High | ✅ Semantic | Synthetic | GitHub |
| **MESH2IR** | ⚠️ Meshes | ✅ Many | Many | ⭐⭐⭐⭐ High | Mesh-based | Synthetic | GitHub |
| **OpenAIR** | ⚠️ Few | ✅ 100+ | 100+ | ⭐⭐⭐ Medium | Real spaces | Real | Web |
| **dEchorate** | ❌ No | ✅ Many | 1 | ⭐ Low | Controlled | Real | Paper |
| **BUT ReverbDB** | ❌ No | ✅ Many | Multiple | ⭐⭐ Medium | Real | Real | BUT |
| **AIR** | ❌ No | ✅ Many | Multiple | ⭐⭐ Medium | Real | Real | OpenSLR |
| **MeshRIR** | ❌ No | ✅ High-res | 1-2 | ⭐ Low | Measured | Real | Website |
| **RIR-Mega** | ❌ No | ✅ 40K | Many | ⭐⭐⭐ High | Simulated | Synthetic | Check paper |

**Legend**:
- ✅ = Directly available and paired
- ⚠️ = Available but requires rendering/processing
- ❌ = Not available
- ⭐ = Diversity rating (1-5 stars)

---

## Recommended Dataset Strategy

### Phase 1: Proof of Concept (Real Paired Data)

**Use**: Real Acoustic Fields (RAF)

```
Training Data:
- 86K real IRs + 11.4K images
- High spatial density
- Real-world acoustic properties

Approach:
- Train on RAF empty + furnished
- Validate spatial interpolation
- Test material-aware modeling (empty vs furnished)

Expected Outcome:
- Working image-to-IR model
- Limited to similar room types
- Proof that approach works
```

**Pros**:
- Quick start with real paired data
- High quality ground truth
- Published benchmark

**Cons**:
- Limited generalization (1 room)
- May overfit to specific acoustic space

---

### Phase 2: Scale Up (Synthetic Diversity)

**Use**: GWA Dataset + Image Rendering

```
Data Pipeline:
1. Download GWA (2M IRs, 6.8K rooms)
2. Download 3D-FRONT meshes
3. Render images using Blender Python API:
   - Random camera positions
   - Various lighting conditions
   - Different furniture configurations
4. Pair rendered images with GWA IRs

Training Data:
- RAF: 86K (real)
- GWA: 1-2M (synthetic, diverse)
- Total: 1-2M+ paired samples

Approach:
- Pre-train on large GWA dataset
- Fine-tune on real RAF data
- Validate on OpenAIR (real spaces)
```

**Blender Rendering Script** (pseudocode):
```python
import bpy
import json

def render_room_images(mesh_path, ir_metadata, num_views=10):
    # Load mesh
    bpy.ops.import_scene.obj(filepath=mesh_path)

    # Set materials based on semantic labels
    assign_materials_from_semantics(ir_metadata['materials'])

    # Generate random camera positions
    for i in range(num_views):
        camera_pos = random_position_in_room()
        camera_rot = random_rotation()

        # Set camera
        bpy.data.objects['Camera'].location = camera_pos
        bpy.data.objects['Camera'].rotation_euler = camera_rot

        # Render
        output_path = f"renders/{ir_metadata['id']}_view{i}.png"
        bpy.context.scene.render.filepath = output_path
        bpy.ops.render.render(write_still=True)

        # Save metadata
        save_pairing(output_path, ir_metadata['ir_path'], camera_pos)
```

**Pros**:
- Massive scale (1M+ samples)
- Very diverse acoustic environments
- Material labels available
- Controllable rendering

**Cons**:
- Rendering time (several days for full dataset)
- Synthetic images (domain gap)
- Requires compute resources

---

### Phase 3: Fine-Tune on Real Diversity

**Use**: OpenAIR + Custom Photography

```
Augmentation:
1. Download OpenAIR IRs (~100 spaces)
2. Find/take photos of those spaces:
   - Search online for famous locations
   - Visit accessible spaces
   - Use Street View for some
3. Manual pairing

Training:
- Pre-trained: RAF + GWA (1M+ samples)
- Fine-tune: OpenAIR + photos (100+ samples)
- Test: Hold-out real spaces

Approach:
- Use pre-trained model as initialization
- Fine-tune on real diverse spaces
- Small learning rate (avoid catastrophic forgetting)
```

**Pros**:
- Real-world diverse spaces
- Handles domain gap
- Famous locations (good for demos)

**Cons**:
- Manual effort required
- Small dataset (100s not 1000s)
- Image quality may vary

---

### Phase 4: Custom Synthetic Data (Fill Gaps)

**Use**: pyroomacoustics + Blender

```python
# Generate specific scenarios not well-covered

import pyroomacoustics as pra
import numpy as np

def generate_custom_room(scenario="dead_room"):
    if scenario == "dead_room":
        # Recording booth / dead room
        materials = {'walls': 0.9, 'ceiling': 0.85, 'floor': 0.7}
        room_size = [3, 3, 2.5]  # Small

    elif scenario == "live_room":
        # Concrete basement / live room
        materials = {'walls': 0.02, 'ceiling': 0.03, 'floor': 0.05}
        room_size = [6, 8, 2.8]

    elif scenario == "concert_hall":
        # Large reverberant space
        materials = {'walls': 0.1, 'ceiling': 0.15, 'floor': 0.2}
        room_size = [20, 30, 10]

    # Create room
    room = pra.ShoeBox(room_size, materials=materials, fs=48000)

    # Add source and mic
    room.add_source([room_size[0]/2, room_size[1]/2, 1.5])
    room.add_microphone([room_size[0]*0.7, room_size[1]*0.3, 1.2])

    # Compute IR
    room.compute_rir()
    ir = room.rir[0][0]

    # Render matching image in Blender
    image = render_blender_room(room_size, materials, camera_pos)

    return image, ir, metadata

# Generate 1000 rooms per scenario
for scenario in ['dead_room', 'live_room', 'concert_hall', ...]:
    for i in range(1000):
        img, ir, meta = generate_custom_room(scenario)
        save_dataset(img, ir, meta)
```

**Pros**:
- Fill specific gaps (dead rooms, extreme reverb, etc.)
- Full control over parameters
- Known ground truth

**Cons**:
- Simplified room shapes (shoebox)
- Synthetic (domain gap)
- Time investment

---

## Final Recommended Pipeline

### Complete Training Dataset

| Source | Images | IRs | Use |
|--------|--------|-----|-----|
| **RAF** | 11.4K | 86K | Real paired data (highest quality) |
| **SoundSpaces** | 55K | 55K | Large-scale ready-to-use (real images + sim IRs) |
| **GWA** (rendered) | 500K-1M | 500K-1M | Maximum diversity (pre-training) |
| **OpenAIR** (matched) | 100 | 100 | Real diversity (fine-tune) |
| **Custom synthetic** | 10K | 10K | Fill gaps (augmentation) |
| **Total** | ~600K-1M | ~600K-1M | Complete dataset |

### Training Strategy

```
Stage 1: Pre-training on GWA
- Model: ResNet18 encoder + GRU decoder
- Data: 500K-1M synthetic (GWA rendered)
- Epochs: 50-100
- Goal: Learn general image → IR mapping

Stage 2: Fine-tuning on RAF
- Data: 86K real (RAF)
- Epochs: 20-30
- Learning rate: 1/10 of pre-training
- Goal: Adapt to real-world data

Stage 3: Fine-tuning on diverse real
- Data: 100 OpenAIR + photos
- Epochs: 10-20
- Learning rate: 1/100 of pre-training
- Goal: Generalize to diverse spaces

Stage 4: Augmentation with custom
- Data: Mix all sources
- Epochs: 10
- Goal: Polish and handle edge cases
```

### Validation Split

```
Validation Set (hold-out):
- RAF: 10% (8.6K samples) - test spatial interpolation
- GWA: 5% (25-50K samples) - test diversity
- OpenAIR: 20% (20 spaces) - test real generalization
- Custom: 10% (1K samples) - test edge cases
```

---

## Tools for Dataset Preparation

### 3D Rendering
- **Blender 3.x+** with Python API
- Scripts: Batch rendering, material assignment, camera placement

### IR Simulation
- **pyroomacoustics**: Python library for room acoustics
- **ODEON**: Commercial (accurate but expensive)
- **CATT-Acoustic**: Commercial

### Image Processing
- **OpenCV**: Image preprocessing
- **PIL/Pillow**: Image I/O
- **albumentation**: Data augmentation

### Data Management
- **HDF5/H5py**: Store large paired datasets efficiently
- **PyTorch Dataset**: Custom dataset loaders
- **WebDataset**: Efficient streaming from cloud storage

---

## Quick Start Guide

### Option 1: Fastest Start (SoundSpaces) ⭐ RECOMMENDED

```bash
# 1. Install SoundSpaces
pip install soundspaces

# 2. Download dataset
git clone https://github.com/facebookresearch/sound-spaces.git
cd sound-spaces
# Follow setup instructions in README

# 3. Download Matterport3D data (requires academic license)
# Register at: https://niessner.github.io/Matterport/
# Follow download instructions

# 4. Load and explore
python explore_soundspaces.py

# 5. Train initial model
python train_image2ir.py --dataset SoundSpaces --epochs 50
```

**Timeline**: 1-2 weeks to get started
**Pros**: Ready-to-use, 55K samples, 82 diverse rooms, no rendering needed!

---

### Option 2: Highest Quality (RAF only)

```bash
# 1. Install AWS CLI
pip install awscli

# 2. Download RAF dataset
git clone https://github.com/facebookresearch/real-acoustic-fields.git
cd real-acoustic-fields
# Follow download instructions in README

# 3. Load and explore
python explore_raf.py

# 4. Train initial model
python train_image2ir.py --dataset RAF --epochs 50
```

**Timeline**: 1-2 weeks to get started
**Pros**: Real measured IRs (highest quality)
**Cons**: Limited to 1 room (may overfit)

---

### Option 3: Full Pipeline (SoundSpaces + RAF + GWA)

```bash
# 1. Download SoundSpaces (see Option 1)
# 2. Download RAF (see Option 2)

# 3. Download GWA
git clone https://github.com/GAMMA-UMD/GWA.git
cd GWA
# Follow download instructions

# 4. Download 3D-FRONT (for meshes)
# Register and download from 3D-FRONT website

# 5. Render images from GWA meshes
python render_gwa_images.py --num_views 5 --output_dir ./gwa_rendered

# 6. Combine datasets
python create_combined_dataset.py \
  --soundspaces ./SoundSpaces \
  --raf ./RAF \
  --gwa ./GWA \
  --output ./combined

# 7. Train model with staged approach
# Stage 1: Pre-train on GWA (diversity)
python train_image2ir.py --dataset ./combined/gwa --epochs 50

# Stage 2: Fine-tune on SoundSpaces (bridge sim/real)
python train_image2ir.py --dataset ./combined/soundspaces --pretrained ./models/gwa_model.pth --epochs 30

# Stage 3: Fine-tune on RAF (real quality)
python train_image2ir.py --dataset ./combined/raf --pretrained ./models/soundspaces_model.pth --epochs 20
```

**Timeline**: 4-8 weeks (including rendering time)
**Pros**: Maximum quality and diversity
**Cons**: Significant effort, requires compute resources

---

## Additional Resources

### Papers to Read

**Dataset Papers**:
1. Real Acoustic Fields (Chen et al., CVPR 2024) - arXiv:2403.18821 ⭐ Dataset
2. GWA Dataset (Tang et al., SIGGRAPH 2022) - arXiv:2204.01787 ⭐ Dataset
3. SoundSpaces (Chen et al., ECCV 2020) ⭐ Dataset
4. MESH2IR (Ratnarajah et al., ACM MM 2022) - Method + Dataset

**Method Papers** (using existing datasets):
1. Image2Reverb (Singh et al., ICCV 2021) - arXiv:2103.14201 - Custom data
2. AV-RIR (Ratnarajah et al., CVPR 2024) - arXiv:2312.00834 - Uses SoundSpaces
3. FAST-RIR (Ratnarajah et al.) - arXiv:2110.04057 - IR generation method

### Code Repositories

**Datasets**:
- Real Acoustic Fields: https://github.com/facebookresearch/real-acoustic-fields
- SoundSpaces: https://github.com/facebookresearch/sound-spaces
- GWA: https://github.com/GAMMA-UMD/GWA
- MESH2IR: https://github.com/anton-jeran/MESH2IR

**VST Development**:
- JUCE: https://github.com/juce-framework/JUCE
- RTNeural: https://github.com/jatinchowdhury18/RTNeural

**Simulation & Rendering**:
- pyroomacoustics: https://github.com/LCAV/pyroomacoustics
- Blender Python API: https://docs.blender.org/api/current/

### Communities
- r/audioengineering
- r/DSP
- Audio Developer Conference (ADC)
- JUCE Forum
- KVR Audio Forum

---

## License Considerations

**RAF**: Meta AI Research license (check GitHub)
**SoundSpaces**: Facebook AI Research license, Matterport3D requires academic license
**GWA**: Academic/research use, 3D-FRONT license required
**OpenAIR**: Creative Commons (check specific licenses per IR)
**Matterport3D**: Requires academic registration and license agreement
**3D-FRONT**: Requires registration and license agreement

Always check and comply with dataset licenses before use, especially for commercial applications. Most datasets require academic licenses for research use and may have restrictions on commercial applications.

---

## Summary

For your pic2IR-VST project, you have excellent dataset options:

### Available Paired Image + IR Datasets:

1. ✅ **RAF (Real Acoustic Fields)** - 86K real IRs + 11.4K real images
   - Highest quality, but limited to 1 room

2. ✅ **SoundSpaces** - 55K simulated IRs + RGB-D from 82 real scanned homes
   - Ready-to-use, good diversity, no rendering needed!

3. ✅ **GWA + 3D-FRONT** - 2M+ IRs from 6,800+ rooms (render images yourself)
   - Maximum diversity for pre-training

4. ✅ **OpenAIR + photos** - 100+ real famous spaces (manual photo matching)
   - Real-world polish and validation

### Recommended Strategy:

**Quick Start Path** (easiest):
1. **SoundSpaces** - 55K ready-to-use samples (no rendering!)
2. Fine-tune on **RAF** - Real measurements for quality
3. Validate on **OpenAIR** - Real diverse spaces

**Maximum Quality Path** (more effort):
1. Pre-train on **GWA** (rendered) - 500K-1M samples for diversity
2. Fine-tune on **SoundSpaces** - 55K to bridge sim/real gap
3. Fine-tune on **RAF** - Real measurements for final quality
4. Polish with **OpenAIR** - Famous acoustic spaces

**Bottom Line**: You have access to 600K-1M+ training samples combining real and synthetic data. This is more than enough to train a state-of-the-art image-to-IR model!

### Important Note on Methods vs Datasets:

- **AV-RIR** (CVPR 2024) is a *method*, not a dataset - it uses SoundSpaces
- **Image2Reverb** (ICCV 2021) is a *method* - uses custom data (not publicly released)
- **MESH2IR** is both a method and dataset

Always distinguish between papers describing methods and papers releasing datasets!

Good luck with your project!
