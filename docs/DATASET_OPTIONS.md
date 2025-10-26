# SoundSpaces Dataset Options for pic2IR-VST

This guide clarifies which datasets SoundSpaces supports and which have pre-computed audio available.

---

## Understanding SoundSpaces Dataset Support

**SoundSpaces mentions these datasets**: Matterport3D, Replica, HM3D, Gibson, etc.

**BUT only 2 have downloadable pre-computed RIRs**: Matterport3D and Replica

### Two Modes of Operation:

| Mode | Datasets | How it Works | Speed |
|------|----------|--------------|-------|
| **SoundSpaces 1.0** | Matterport3D, Replica | Download pre-computed RIRs | ✅ Fast (ready to use) |
| **SoundSpaces 2.0** | ANY 3D mesh (HM3D, Gibson, custom) | Real-time audio rendering | ❌ Slow (compute during training) |

**For pic2IR-VST training**: Use SoundSpaces 1.0 with pre-computed RIRs!

---

## Option 1: Matterport3D (Recommended)

### Overview
- **Scenes**: 85 real scanned residential environments
- **RIR Samples**: ~55,000 room impulse responses
- **Scene Types**: Homes, apartments (living rooms, bedrooms, kitchens, etc.)
- **Download Size**: ~682 GB (RIRs) + ~10-50 GB (scenes)
- **Registration**: Required (1-2 days approval)

### Pros:
- ✅ Largest dataset with most variety
- ✅ Real scanned environments
- ✅ ~55K training samples
- ✅ Well-documented and tested

### Cons:
- ❌ Requires academic approval (1-2 day wait)
- ❌ Larger download size

### Download Steps:

**1. Register for Matterport3D** (Do this first - it takes 1-2 days!)
```bash
# Go to: https://niessner.github.io/Matterport/
# Fill out academic Terms of Use
# Wait for approval email
```

**2. Download SoundSpaces RIRs for Matterport3D**
```bash
cd /home/ak/pic2IR-vst/sound-spaces/data
wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds.tar.xz
tar -xvf sounds.tar.xz

wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata.tar.xz
tar -xvf metadata.tar.xz
```

**3. After approval: Download Matterport3D scenes**
```bash
cd /home/ak/pic2IR-vst/data/scene_datasets
mkdir -p mp3d
cd mp3d
python2 download_mp.py --task habitat -o .
```

See [MATTERPORT3D_DOWNLOAD_GUIDE.md](MATTERPORT3D_DOWNLOAD_GUIDE.md) for detailed instructions.

---

## Option 2: Replica (Quick Start - No Approval Needed!)

### Overview
- **Scenes**: 18 high-quality indoor environments
- **RIR Samples**: ~6,000-10,000 room impulse responses (estimated)
- **Scene Types**: Apartments, hotel rooms, offices
- **Download Size**: ~81 GB (RIRs) + ~10 GB (scenes)
- **Registration**: NOT required!

### Pros:
- ✅ **No approval needed** - start immediately!
- ✅ Smaller download (faster to get started)
- ✅ High-quality photorealistic scenes
- ✅ Good for proof-of-concept and initial testing

### Cons:
- ❌ Only 18 scenes (vs 85 in Matterport3D)
- ❌ Fewer training samples
- ❌ Less variety

### Download Steps:

**1. Download Replica RIRs**
```bash
cd /home/ak/pic2IR-vst/sound-spaces/data

# Download Replica audio data
wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds_replica.tar.xz
tar -xvf sounds_replica.tar.xz

wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata_replica.tar.xz
tar -xvf metadata_replica.tar.xz
```

**2. Download Replica scenes** (No approval needed!)
```bash
cd /home/ak/pic2IR-vst/data/scene_datasets
wget http://dl.fbaipublicfiles.com/habitat/ReplicaDataset.zip
unzip ReplicaDataset.zip
```

**3. Verify**
```bash
source /home/ak/pic2IR-vst/venv_soundspaces/bin/activate
python explore_soundspaces_data.py  # Update script to point to Replica
```

---

## Option 3: Generate Custom RIRs with SoundSpaces 2.0 (Advanced)

### Overview

**SoundSpaces 2.0** can generate RIRs for ANY 3D mesh using RLRAudioPropagation!
- **Works with**: HM3D, custom scenes, any .glb mesh
- **Technology**: Ray-tracing based acoustic simulator
- **Output**: Binaural, ambisonic, or mono RIRs

### Important Limitations:

**Licensing**:
- ⚠️ **RLRAudioPropagation is CC-BY-NC (Non-Commercial only!)**
- SoundSpaces repo: CC-BY-4.0
- Habitat-Sim: MIT
- **For commercial projects**: Only use RIRs as training data, not in deployment

**Technical**:
- ❌ Binary-only (cannot modify rendering algorithm)
- ❌ Slower than pre-computed (real-time computation)
- ✅ But very flexible!

### Use Cases:

**Good for**:
- Data augmentation (generate more variety)
- Testing on custom scenes
- Research and experimentation

**NOT recommended for**:
- Primary training data (use pre-computed instead)
- Commercial RIR generation at runtime
- Real-time VST plugin audio rendering

### Example Usage:

```python
from soundspaces.continuous_simulator import ContinuousAudioSimulator

# Initialize simulator
sim = ContinuousAudioSimulator(
    scene_mesh="data/scene_datasets/hm3d/scene.glb",
    sample_rate=48000
)

# Generate RIR
rir = sim.compute_rir(
    source_position=[1.0, 1.5, 2.0],
    listener_position=[3.0, 1.5, 2.0]
)

# Save for training
import soundfile as sf
sf.write('custom_rir.wav', rir, 48000)
```

### Recommendation for pic2IR-VST:

**Primary training**: Use pre-computed RIRs (Replica/Matterport3D)
**Optional augmentation**: Generate additional samples with SoundSpaces 2.0
**Deployment**: Trained model is yours (not restricted by RIR training data licenses)

See: https://github.com/facebookresearch/rlr-audio-propagation for RLRAudioPropagation details.

---

## Recommended Strategy

### For Maximum Performance:

**Use both datasets!**
1. **Start with Replica** (quick, no approval)
   - Implement and test your dataset loader
   - Train initial baseline model
   - Verify training pipeline works

2. **Add Matterport3D** (after approval)
   - Expand to larger dataset
   - Improve model with more variety
   - Fine-tune on combined dataset

### Timeline:

**Today** (can start immediately):
```bash
# Setup environment
./setup_soundspaces.sh
source venv_soundspaces/bin/activate

# Download Replica (no approval needed!)
cd sound-spaces/data
wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds_replica.tar.xz
tar -xvf sounds_replica.tar.xz
cd ../../data/scene_datasets
wget http://dl.fbaipublicfiles.com/habitat/ReplicaDataset.zip
unzip ReplicaDataset.zip

# Start exploring and training on Replica!
```

**Tomorrow** (while Replica trains):
- Register for Matterport3D
- Wait for approval (1-2 days)

**In 3-4 days** (after approval):
- Download Matterport3D
- Expand dataset to include both Replica + Matterport3D
- Retrain on combined dataset

---

## Comparison Table

| Feature | Replica | Matterport3D | HM3D + SoundSpaces 2.0 | Custom Scenes + SS2.0 |
|---------|---------|--------------|------------------------|----------------------|
| **Pre-computed RIRs** | ✅ YES | ✅ YES | ❌ NO | ❌ NO |
| **Can Generate RIRs** | ✅ YES (SS2.0) | ✅ YES (SS2.0) | ✅ YES (SS2.0) | ✅ YES (SS2.0) |
| **Approval Required** | ❌ NO | ✅ YES (1-2 days) | ✅ YES (1-2 days) | ❌ NO |
| **Number of Scenes** | 18 | 85 | 1,000 | Unlimited |
| **Ready RIR Samples** | ~6K-10K | ~55K | 0 | 0 |
| **Generation Speed** | Slow (ray-trace) | Slow (ray-trace) | Slow (ray-trace) | Slow (ray-trace) |
| **Commercial Use** | ⚠️ Training only* | ⚠️ Training only* | ⚠️ Training only* | ⚠️ Training only* |
| **Download Size** | ~91 GB | ~692 GB | ~50-100 GB | Your data |
| **Time to Start** | Today! | 1-2 days | 1-2 days | Today! |
| **Best For** | Quick start | Maximum samples | Augmentation | Augmentation |

*RLRAudioPropagation is CC-BY-NC (non-commercial). Use generated RIRs for training only. Trained model can be commercial.

---

## Summary: What Should I Download?

### If you want to start RIGHT NOW:
**→ Use Replica** (Option 2)
- No approval needed
- Download and start training today
- Good for proof-of-concept

### If you want maximum performance:
**→ Use Matterport3D** (Option 1)
- Register today (takes 1-2 days)
- Download SoundSpaces RIRs while waiting
- Most training samples and variety

### Best approach:
**→ Use BOTH!**
1. Start with Replica today (while waiting for Matterport3D approval)
2. Train baseline model on Replica
3. Add Matterport3D when approved
4. Retrain on combined dataset

---

## Updated Download Scripts

I'll create two download scripts:
- `download_replica_data.sh` - Get started immediately
- `download_soundspaces_data.sh` - Existing Matterport3D script

See [NEXT_STEPS.md](NEXT_STEPS.md) for step-by-step instructions.

---

## Questions?

- **Replica dataset**: https://github.com/facebookresearch/Replica-Dataset
- **Matterport3D**: https://niessner.github.io/Matterport/
- **SoundSpaces**: https://github.com/facebookresearch/sound-spaces
- **Habitat-Sim**: https://github.com/facebookresearch/habitat-sim

Good luck! 🚀
