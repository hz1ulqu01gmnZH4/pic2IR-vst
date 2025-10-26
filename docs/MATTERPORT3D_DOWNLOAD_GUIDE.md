# Matterport3D Download Guide for SoundSpaces

This guide explains exactly which Matterport3D files you need and how to download them.

---

## ⚠️ IMPORTANT: Matterport3D vs HM3D

**DO NOT confuse these two datasets!**

| Dataset | For SoundSpaces? | Registration | Repository |
|---------|------------------|--------------|------------|
| **Matterport3D (original)** | ✅ **YES - THIS ONE!** | https://niessner.github.io/Matterport/ | N/A (download via email script) |
| **HM3D (Habitat-Matterport 3D)** | ❌ **NO - Wrong dataset!** | https://matterport.com/habitat-matterport-3d-research-dataset | https://github.com/matterport/habitat-matterport-3dresearch |

**Why this matters**:
- **Matterport3D** (original): 90 buildings, 82-85 used by SoundSpaces, has paired audio IRs
- **HM3D**: 1,000 different buildings, NO SoundSpaces audio, different scene IDs

**For pic2IR-VST with SoundSpaces**: You MUST use **original Matterport3D**, NOT HM3D!

---

## TL;DR - What You Need

**For SoundSpaces + pic2IR-VST, you need**:
- ✅ Matterport3D scenes in **.glb format** (for Habitat-Sim rendering)
- ✅ **Only the "habitat" task version** (not the full dataset!)
- ✅ 82-85 scenes that SoundSpaces uses
- ❌ NOT the full Matterport3D dataset (saves ~hundreds of GB!)

**Download size**: ~10-50 GB (vs. full dataset ~1TB+)

---

## Step 1: Get Matterport3D Access

### Register (if not done yet)

1. Go to: https://niessner.github.io/Matterport/
2. Click "Matterport3D Dataset"
3. Fill out the **Terms of Use** agreement
4. Select "Academic/Research" use
5. Submit and wait for approval (1-2 days)

### After Approval

You'll receive an email with:
- Download script: `download_mp.py`
- Instructions
- Your access credentials

---

## Step 2: Download ONLY What You Need

**IMPORTANT**: You do NOT need the full Matterport3D dataset!

### Option A: Download Habitat Task Files (Recommended)

Use the official script with the `--task habitat` flag:

```bash
# Navigate to where you want to store the data
cd /home/ak/pic2IR-vst/data/scene_datasets

# Create directory
mkdir -p mp3d
cd mp3d

# Download ONLY habitat files (requires Python 2.7)
python2 download_mp.py --task habitat -o .

# Alternative if you only have Python 3:
# Install Python 2.7 first:
# sudo apt install python2  # Ubuntu/Debian
# brew install python@2  # macOS
```

**What this downloads**:
- Scene meshes in .glb format
- Textures and materials
- Scene metadata
- **Size**: ~10-50 GB (much smaller than full dataset!)

**What this DOES NOT download**:
- Raw point clouds
- High-res panoramas you don't need
- Extra data formats
- Saves ~hundreds of GB!

---

### Option B: Test with One Scene First

Before downloading everything, test with a single example scene:

```bash
# Activate your environment
source /home/ak/pic2IR-vst/venv_soundspaces/bin/activate

# Download one test scene
python -m habitat_sim.utils.datasets_download \
  --uids mp3d_example_scene \
  --data-path /home/ak/pic2IR-vst/data
```

**This downloads**: 1 scene (~100-500 MB)
**Good for**: Testing your setup before downloading all 82 scenes

---

## Step 3: Verify Downloaded Files

After download completes, your directory structure should look like:

```
data/scene_datasets/mp3d/
├── 17DRP5sb8fy/
│   ├── 17DRP5sb8fy.glb              # Scene mesh
│   ├── 17DRP5sb8fy.house           # Scene metadata
│   └── 17DRP5sb8fy.navmesh         # Navigation mesh
├── 1LXtFkjw3qL/
│   ├── 1LXtFkjw3qL.glb
│   ├── 1LXtFkjw3qL.house
│   └── 1LXtFkjw3qL.navmesh
├── ... (80 more scenes)
└── mp3d.scene_dataset_config.json   # Important config file!
```

**Check**:
```bash
# Count scenes
ls -l data/scene_datasets/mp3d | grep "^d" | wc -l
# Should show 82-85 directories

# Check .glb files
find data/scene_datasets/mp3d -name "*.glb" | wc -l
# Should show 82-85 .glb files
```

---

## Step 4: Download Scene Dataset Config

**IMPORTANT**: You need this config file for Habitat-Sim to work!

```bash
cd /home/ak/pic2IR-vst/data/scene_datasets/mp3d

# Download the scene dataset config
wget https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/data/scene_datasets/mp3d/mp3d.scene_dataset_config.json
```

**What this does**: Tells Habitat-Sim how to load the scenes

---

## Understanding Matterport3D Files

### Files You'll See:

| File Extension | Purpose | Needed? |
|----------------|---------|---------|
| **.glb** | 3D scene mesh (glTF binary) | ✅ YES - For rendering |
| **.house** | Scene metadata (rooms, etc.) | ✅ YES - For navigation |
| **.navmesh** | Navigation mesh | ✅ YES - For agent movement |
| **.obj** | Alternative mesh format | ❌ NO - .glb is used |
| **.ply** | Point cloud | ❌ NO - Not needed |
| **.jpg/.png** | Pre-rendered panoramas | ❌ NO - We render our own |

### Scenes Used by SoundSpaces:

SoundSpaces uses **82-85 scenes** from Matterport3D. The scenes include residential homes with various room types:
- Living rooms
- Bedrooms
- Kitchens
- Bathrooms
- Hallways
- Offices
- Dining rooms

**Examples**:
- `17DRP5sb8fy` - Multi-floor residence
- `1LXtFkjw3qL` - House with open layout
- `1pXnuDYAj8r` - Traditional home layout
- ... (79 more)

---

## Troubleshooting

### Issue: "download_mp.py requires Python 2.7"

**Solution**: Install Python 2.7 (still needed for Matterport download script)

```bash
# Ubuntu/Debian
sudo apt install python2

# macOS
brew install python@2

# Verify
python2 --version
# Should show: Python 2.7.x

# Run download with Python 2
python2 download_mp.py --task habitat -o ./data/scene_datasets/mp3d
```

### Issue: "Permission denied" or "Authentication failed"

**Solution**: Make sure you:
1. Received approval email from Matterport
2. Have access credentials
3. Using the download script from the approval email

### Issue: Download is very slow

**Solution**:
- Matterport servers can be slow
- Download runs for several hours (be patient!)
- You can pause and resume
- Consider downloading overnight

### Issue: "Out of disk space"

**Solution**:
- Habitat task version: ~10-50 GB
- Full dataset: ~1TB+ (DON'T download this!)
- Free up space: `df -h` to check

### Issue: Can't find download_mp.py

**Solution**:
- Script comes in approval email attachment
- Or download from Matterport after logging in
- Must be logged in to Matterport website

---

## Alternative: Use HM3D Instead (Optional - NOT recommended for SoundSpaces)

**⚠️ WARNING**: HM3D is a **different dataset** with **different scenes**!

If Matterport3D approval is taking too long AND you want to experiment with a different dataset, consider **Habitat-Matterport 3D (HM3D)**:

```bash
python -m habitat_sim.utils.datasets_download \
  --uids hm3d_minival \
  --data-path ./data
```

**Pros**:
- No approval needed
- Smaller download
- Works with Habitat-Sim

**Cons**:
- ❌ **Different scenes than SoundSpaces used** (scene IDs don't match!)
- ❌ **Does NOT have SoundSpaces pre-computed RIRs**
- ❌ Would need to generate RIRs yourself with pyroomacoustics
- ❌ Cannot use the 55K ready-to-use SoundSpaces samples

**Recommendation**: **Wait for Matterport3D approval** for best compatibility with SoundSpaces. HM3D is only useful if you plan to generate your own IRs using physical simulation.

---

## What Happens After Download?

Once you have Matterport3D scenes:

### 1. Test Habitat-Sim Rendering

```python
import habitat_sim

# Load a scene
scene_path = "data/scene_datasets/mp3d/17DRP5sb8fy/17DRP5sb8fy.glb"

# Configure simulator
backend_cfg = habitat_sim.SimulatorConfiguration()
backend_cfg.scene_id = scene_path

# Create simulator
sim = habitat_sim.Simulator(backend_cfg)

# Render an image
obs = sim.get_sensor_observations()
rgb = obs["color_sensor"]

print(f"Rendered image shape: {rgb.shape}")  # Should be (height, width, 3)
```

### 2. Pair with SoundSpaces RIRs

```python
# You now have:
# - Images: Rendered from Matterport3D .glb files
# - IRs: From SoundSpaces sounds.tar.xz
# - Metadata: Positions, room info, etc.

# Can create paired (image, IR) samples!
```

### 3. Implement Dataset Loader

See `GETTING_STARTED_SOUNDSPACES.md` for complete implementation.

---

## Summary: Exact Download Steps

### After Matterport3D Approval Email:

```bash
# 1. Navigate to data directory
cd /home/ak/pic2IR-vst/data/scene_datasets
mkdir -p mp3d
cd mp3d

# 2. Download with Python 2.7 (from approval email attachment)
python2 download_mp.py --task habitat -o .

# 3. Wait for download (several hours)
# Progress will be shown

# 4. Download config file
wget https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/data/scene_datasets/mp3d/mp3d.scene_dataset_config.json

# 5. Verify download
ls -l | grep "^d" | wc -l  # Should show ~82-85 scenes
find . -name "*.glb" | wc -l  # Should show ~82-85 .glb files

# 6. Test with Habitat-Sim (see above)
```

**Total time**: 2-6 hours depending on connection
**Total size**: ~10-50 GB (habitat task only)

---

## Quick Reference

| Item | Download | Size | Format | Needed? |
|------|----------|------|--------|---------|
| **SoundSpaces RIRs** | `wget http://dl.fbaipublicfiles.com/SoundSpaces/sounds.tar.xz` | ~3 GB | WAV | ✅ YES |
| **SoundSpaces Metadata** | `wget http://dl.fbaipublicfiles.com/SoundSpaces/metadata.tar.xz` | ~50 MB | JSON | ✅ YES |
| **Matterport3D (habitat task)** | `python2 download_mp.py --task habitat` | ~10-50 GB | GLB | ✅ YES |
| **Scene config** | `wget ...mp3d.scene_dataset_config.json` | ~10 KB | JSON | ✅ YES |
| **Full Matterport3D** | DON'T download | ~1TB+ | Various | ❌ NO |

---

## Next Steps

After downloading:

1. ✅ Verify files are in correct locations
2. ✅ Test Habitat-Sim can load scenes
3. ✅ Implement dataset loader (pair images with IRs)
4. ✅ Start training!

See `GETTING_STARTED_SOUNDSPACES.md` for implementation details.

---

**Questions?**
- Check Habitat-Sim docs: https://aihabitat.org/
- Check SoundSpaces GitHub: https://github.com/facebookresearch/sound-spaces
- Matterport3D: https://niessner.github.io/Matterport/

Good luck! 🚀
