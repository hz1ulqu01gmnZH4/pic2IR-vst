# Next Steps - pic2IR-VST

This document outlines the immediate next steps you can take right now to move the project forward.

---

## ✅ What's Done

- [x] Project structure created
- [x] Research completed on datasets and approaches
- [x] Documentation written (CLAUDE.md, DATASETS.md, LICENSE_INFO.md)
- [x] Setup scripts created
- [x] VST3 SDK licensing verified (MIT - no restrictions!)

---

## 🚀 What You Can Do RIGHT NOW

### Step 1: Run Initial Setup (5 minutes)

```bash
cd /home/ak/pic2IR-vst

# Run setup script
./setup_soundspaces.sh

# Activate environment
source venv_soundspaces/bin/activate
```

**This will**:
- Create virtual environment
- Install Python dependencies
- Clone SoundSpaces repository

---

### Step 2: Register for Matterport3D (5 minutes, then wait 1-2 days)

While the dependencies install, register for Matterport3D access:

1. Go to: https://niessner.github.io/Matterport/
2. Fill out the "Terms of Use" form
3. Submit for academic use
4. Wait for approval email (typically 1-2 days)

**You need this for**: RGB-D images from scanned environments

---

### Step 3: Download SoundSpaces Audio Data (30 min - 2 hours)

**While waiting for Matterport3D approval**, download the impulse response data:

```bash
# Make sure you're in the project directory
cd /home/ak/pic2IR-vst

# Activate environment
source venv_soundspaces/bin/activate

# Run download script
./download_soundspaces_data.sh
```

**This downloads**:
- ~55,000 room impulse responses (RIRs)
- Metadata for 82 scanned scenes
- ~2-3 GB of data

**Time**: 30 minutes to 2 hours depending on your connection

---

### Step 4: Explore the Data (10 minutes)

Once download completes:

```bash
# Explore the downloaded data
python explore_soundspaces_data.py
```

**This will**:
- Check installation
- List available scenes
- Analyze RIR characteristics
- Create visualizations
- Show dataset statistics

**Output**: `rir_visualization.png` with time/frequency analysis

---

### Step 5: Study the Baseline Model (15 minutes)

While data downloads, read the training script:

```bash
# Open in your editor
code train_baseline_model.py
# or
vim train_baseline_model.py
```

**Understand**:
- ResNet18 encoder architecture
- GRU decoder for sequential generation
- Training loop structure
- Loss function (MSE)

**Note**: This script has placeholder dataset loader - you'll implement the real one later

---

## 📅 Timeline (Parallel Tasks)

### Today (Can do immediately):
- ✅ Run `./setup_soundspaces.sh` (5 min)
- ✅ Register for Matterport3D (5 min, then wait)
- ✅ Start download: `./download_soundspaces_data.sh` (starts immediately)
- ✅ While downloading: Read `train_baseline_model.py`

### Tomorrow (After download completes):
- ⏳ Run `python explore_soundspaces_data.py`
- ⏳ Study the RIR characteristics
- ⏳ Read GETTING_STARTED_SOUNDSPACES.md in detail

### In 1-2 Days (After Matterport3D approval):
- ⏳ Download Matterport3D scene data (see **[MATTERPORT3D_DOWNLOAD_GUIDE.md](MATTERPORT3D_DOWNLOAD_GUIDE.md)**)
  - Use: `python2 download_mp.py --task habitat -o ./data/scene_datasets/mp3d`
  - Only download "habitat" task version (~10-50 GB, NOT the full 1TB+ dataset!)
- ⏳ Implement full dataset loader
- ⏳ Test dataset loader with a few samples

### In 3-4 Days (Once data is ready):
- ⏳ Start training baseline model
- ⏳ Monitor training progress
- ⏳ Evaluate on validation set

---

## 🎯 Current Priority: Get the Data!

The blocking task is **getting the datasets**:

1. **SoundSpaces audio** ← You can do this NOW!
2. **Matterport3D approval** ← Submitted? Great! Now wait.
3. **Matterport3D scenes** ← Do after approval

Once you have the data, everything else moves quickly.

---

## 📝 Detailed Action Items

### Action Item 1: Setup Environment

```bash
cd /home/ak/pic2IR-vst
./setup_soundspaces.sh
```

**Expected output**:
```
✓ Virtual environment created
✓ Dependencies installed
✓ SoundSpaces cloned and installed
```

**If errors**: Check Python version (needs 3.7+)

---

### Action Item 2: Download Audio Data

```bash
source venv_soundspaces/bin/activate
./download_soundspaces_data.sh
```

**Expected output**:
```
Downloading sounds.tar.xz...
✓ Download complete
Extracting sounds.tar.xz...
✓ Extraction complete
Scenes found: 82
Total RIR files: ~55000
```

**If errors**:
- Check internet connection
- Check disk space (need ~5GB free)
- If download fails, you can resume by re-running the script

---

### Action Item 3: Explore Data

```bash
python explore_soundspaces_data.py
```

**Expected output**:
```
✓ SoundSpaces repo
✓ Sounds directory
✓ Metadata directory

Total scenes: 82
First 10 scenes:
  1. 1LXtFkjw3qL
  2. 1pXnuDYAj8r
  ...

RIR files: 672
Sample rate: 48000 Hz
Duration: 2.00 seconds
Approximate RT60: 0.45 seconds

✓ Saved visualization to rir_visualization.png
```

**Check**: Open `rir_visualization.png` - should show 4 plots (waveform, energy decay, spectrogram, frequency response)

---

## 🔧 Troubleshooting

### "sound-spaces directory not found"
**Solution**: Run `./setup_soundspaces.sh` first

### "wget: command not found"
**Solution**:
```bash
# Ubuntu/Debian
sudo apt install wget

# macOS
brew install wget
```

### "tar: command not found"
**Solution**: Should be installed by default on Linux. On Windows, use WSL.

### "ModuleNotFoundError: No module named 'soundfile'"
**Solution**:
```bash
source venv_soundspaces/bin/activate
pip install soundfile matplotlib
```

### Download is too slow
**Solution**:
- Be patient, ~3GB takes time
- Can pause and resume by re-running script
- Downloads are resumable

### Out of disk space
**Solution**:
- Free up ~5GB
- Check with `df -h`
- Clean up unnecessary files

---

## 📊 Progress Tracking

Current status:

- [x] Setup scripts created
- [x] Documentation complete
- [ ] **SoundSpaces audio downloaded** ← DO THIS NOW
- [ ] Matterport3D registered
- [ ] Matterport3D scenes downloaded
- [ ] Dataset loader implemented
- [ ] Baseline model training started

**You're at**: 40% complete for dataset setup!
**Next milestone**: 100% data downloaded

---

## 🎓 Learning While Waiting

While downloads run or waiting for Matterport3D approval:

### Read These Docs:
1. **GETTING_STARTED_SOUNDSPACES.md** - Full dataset guide
2. **CLAUDE.md** - Technical approach
3. **LICENSE_INFO.md** - VST3 licensing (good news!)

### Study These Papers:
1. Image2Reverb (ICCV 2021) - arXiv:2103.14201
2. SoundSpaces (ECCV 2020)
3. Real Acoustic Fields (CVPR 2024) - arXiv:2403.18821

### Watch/Read:
- pyroomacoustics documentation
- RTNeural examples on GitHub
- JUCE tutorials (if going the JUCE route)

---

## 💡 Quick Wins

Things you can do quickly for motivation:

### 1. Generate a Synthetic IR (5 min)
```python
import pyroomacoustics as pra
room = pra.ShoeBox([5, 4, 3], fs=48000, materials=pra.Material(0.2))
room.add_source([2.5, 2, 1.5])
room.add_microphone([3.5, 2.5, 1.2])
room.compute_rir()
import soundfile as sf
sf.write('my_first_ir.wav', room.rir[0][0], 48000)
```

### 2. Visualize an IR (5 min)
```python
import soundfile as sf
import matplotlib.pyplot as plt
ir, sr = sf.read('my_first_ir.wav')
plt.plot(ir)
plt.title('My First Impulse Response!')
plt.savefig('my_ir.png')
```

### 3. Test Model Architecture (5 min)
```python
python train_baseline_model.py --help
# See all the options available
```

---

## 🎯 Success Criteria

You'll know you're ready to train when:

- ✅ SoundSpaces audio data downloaded (~55K IRs)
- ✅ Can run `explore_soundspaces_data.py` successfully
- ✅ See visualizations of RIRs
- ✅ Matterport3D scenes downloaded (after approval)
- ✅ Dataset loader implemented and tested

**Then**: Run `python train_baseline_model.py` and watch your model learn! 🚀

---

## 📞 Need Help?

If stuck:
1. Check troubleshooting section above
2. Re-read GETTING_STARTED_SOUNDSPACES.md
3. Check Steinberg forums for VST3 questions
4. Check SoundSpaces GitHub issues

---

## Summary: Your Immediate Action Plan

```bash
# 1. Setup (do now - 5 min)
./setup_soundspaces.sh

# 2. Register Matterport3D (do now - 5 min)
# Go to: https://niessner.github.io/Matterport/

# 3. Download data (do now - starts in background)
source venv_soundspaces/bin/activate
./download_soundspaces_data.sh

# 4. While downloading: Read documentation
# - GETTING_STARTED_SOUNDSPACES.md
# - train_baseline_model.py

# 5. After download: Explore
python explore_soundspaces_data.py

# 6. After Matterport3D approval: Download scenes
# (Instructions in approval email)

# 7. Implement dataset loader
# (See GETTING_STARTED_SOUNDSPACES.md)

# 8. Start training!
python train_baseline_model.py
```

**You can start steps 1-3 RIGHT NOW!** 🎉

Good luck! 🚀
