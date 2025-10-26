# Pilot: Baseline Model + HunyuanWorld-Mirror Quality Assessment

This pilot tests the feasibility and output quality of combining:
1. **Baseline ResNet18 + GRU model** for image → impulse response generation
2. **HunyuanWorld-Mirror** for depth/geometry extraction

## Quick Start

### 1. Install Dependencies

```bash
source venv_soundspaces/bin/activate

# Core dependencies (should already be installed)
pip install torch torchvision matplotlib soundfile pillow

# Optional for better depth estimation
pip install opencv-python huggingface_hub
```

### 2. Get Sample Room Images

**Option A: Use your own photos**
```bash
mkdir -p sample_images
# Copy your room photos to sample_images/
```

**Option B: Download from free stock photos**
```bash
# Download room interior images from:
# - Unsplash: https://unsplash.com/s/photos/room-interior
# - Pexels: https://www.pexels.com/search/interior-room
# Save to sample_images/
```

**Option C: Use SoundSpaces scenes** (after dataset download)
```bash
# If you've downloaded SoundSpaces, you can render images from scenes
# See GETTING_STARTED_SOUNDSPACES.md for Habitat-Sim rendering
```

### 3. Run Pilot on Single Image

```bash
python pilot_baseline_hunyuan.py --image sample_images/room1.jpg
```

**Outputs** (saved to `pilot_output/`):
- `pilot_results.png` - Comprehensive visualization
- `generated_ir.wav` - Generated impulse response (listen to this!)
- `depth_map.npy` - Depth estimation
- `surface_normals.npy` - Surface normal map

### 4. Run on Multiple Images

```bash
python pilot_baseline_hunyuan.py --test-suite
```

This processes all images in `sample_images/` and creates separate output folders for each.

## What to Evaluate

### 1. Visual Quality

Open `pilot_output/pilot_results.png` and examine:

**Depth Map (Top Middle)**:
- Does it capture room geometry reasonably?
- Are walls/floor/ceiling distinguished?
- Are objects at different depths separated?

**Surface Normals (Top Right)**:
- Do flat surfaces (walls, floor) have consistent normals?
- Do edges show direction changes?
- RGB colors represent XYZ directions

### 2. Audio Quality

Play `pilot_output/generated_ir.wav`:

**Listen for**:
- Early reflection (first ~100ms): Should sound like discrete echoes
- Late reverb (100ms+): Should sound like smooth decay
- Overall character: Does it sound plausible for a room?

**Compare with real IRs**:
```bash
# If you have SoundSpaces downloaded:
play sound-spaces/data/sounds/mp3d/[scene_id]/[some_file].wav

# Compare to your generated IR:
play pilot_output/generated_ir.wav
```

### 3. Acoustic Metrics

Check the console output for:

**RT60 (Reverberation Time)**:
- Small room: 0.2-0.4s
- Medium room: 0.4-0.8s
- Large room: 0.8-2.0s
- Does the RT60 match the visual room size?

**Energy Decay**:
- Should decay smoothly (no gaps)
- Should reach -60dB eventually
- Check the energy decay curve (bottom middle)

### 4. Performance

**Timing (from console output)**:
- Depth estimation: Target <200ms (acceptable for image load)
- IR generation: Target <100ms (acceptable for image load)
- Total: Should be <500ms for real-time usability

**Model Size**:
- Current minimal model: ~10-20M parameters
- Target for VST: <1M parameters
- Note: This pilot uses simplified model

## Expected Results (Current Baseline)

**⚠️ Important Expectations**:

1. **Depth Map**:
   - Currently uses fallback (edge detection) if HunyuanWorld-Mirror not integrated
   - Will be placeholder quality until real model integrated
   - Sufficient for testing pipeline

2. **Generated IR**:
   - Will NOT sound realistic yet (model is untrained!)
   - Purpose is to test architecture and timing
   - Should have plausible structure (decay, shape)
   - Will improve dramatically after training on SoundSpaces

3. **This is a PROOF-OF-CONCEPT**:
   - Tests if the pipeline works end-to-end
   - Validates performance targets
   - Identifies integration issues
   - NOT a quality assessment of final system

## Interpreting Results

### Good Signs ✅

- **Pipeline runs without errors**
- **Timing is <500ms total**
- **IR has exponential decay shape**
- **Depth map shows some spatial structure**
- **Normals show surface orientation**

### Areas for Improvement 🔧

- **IR sounds random/noisy**: Expected (needs training!)
- **Depth map is crude**: Expected (using fallback)
- **RT60 doesn't match room**: Expected (untrained model)

These will improve with:
1. Training on SoundSpaces dataset
2. Integrating real HunyuanWorld-Mirror
3. Adding physical modeling (Phase 2)

## Next Steps After Pilot

### If Pilot Succeeds

1. **Implement full dataset loader**
   - Load SoundSpaces RIRs
   - Pair with rendered images
   - See GETTING_STARTED_SOUNDSPACES.md

2. **Train baseline model**
   - Use `train_baseline_model.py`
   - Train on SoundSpaces data
   - Monitor loss and acoustic metrics

3. **Integrate real HunyuanWorld-Mirror**
   - Install from Hugging Face
   - Replace fallback depth estimator
   - Test improvement in geometry extraction

### If Pilot Fails

**Common Issues**:

1. **CUDA out of memory**
   - Reduce image size
   - Use CPU: `export CUDA_VISIBLE_DEVICES=""`
   - Decrease model hidden dimensions

2. **Missing dependencies**
   ```bash
   pip install torch torchvision matplotlib soundfile pillow opencv-python
   ```

3. **No sample images**
   ```bash
   python pilot_baseline_hunyuan.py --download-samples
   ```

4. **Import errors**
   - Make sure virtual environment is activated
   - Re-run setup: `./setup_soundspaces.sh`

## Advanced Usage

### Custom Model Parameters

```bash
# Edit pilot_baseline_hunyuan.py, line ~235:
model = MinimalImage2IR(
    ir_length=96000,    # 2 seconds at 48kHz
    latent_dim=512,     # Increase for more capacity
    hidden_dim=32       # Increase for more capacity
)
```

### Save Multiple Outputs

```bash
# Run test suite with custom output directory
python pilot_baseline_hunyuan.py --test-suite --output-dir my_pilot_results
```

### Extract Depth Maps Only

```python
# In Python:
from pilot_baseline_hunyuan import HunyuanMirrorWrapper
from PIL import Image

hunyuan = HunyuanMirrorWrapper()
hunyuan.load_model()

image = Image.open('room.jpg')
depth = hunyuan.estimate_depth(image)

import matplotlib.pyplot as plt
plt.imshow(depth, cmap='plasma')
plt.colorbar()
plt.savefig('depth_only.png')
```

## Comparison with Research Goals

This pilot validates key assumptions from CLAUDE.md:

| Requirement | Target | Pilot Result |
|-------------|--------|--------------|
| IR generation time | <100ms | Test and report |
| Depth estimation time | <200ms | Test and report |
| Total latency | <500ms | Test and report |
| Model parameters | <1M | ~10-20M (to be optimized) |
| Real-time capable | Yes | Validate with timing |

## Troubleshooting

### "No module named 'huggingface_hub'"
```bash
pip install huggingface_hub
```

### "CUDA out of memory"
```bash
export CUDA_VISIBLE_DEVICES=""  # Use CPU instead
```

### "No sample images found"
```bash
mkdir sample_images
# Download images or use your own photos
```

### Generated IR sounds completely wrong
**This is expected!** The model is untrained - it's generating random plausible-shaped IRs. Quality will improve after training on SoundSpaces.

## Success Criteria

✅ **Pilot is successful if**:
1. Pipeline runs end-to-end without crashes
2. Timing is within targets (<500ms)
3. Outputs are generated (even if quality is poor)
4. No blocking technical issues identified

The goal is to validate the **approach**, not the **quality** (quality comes from training).

## Questions or Issues?

See:
- `CLAUDE.md` for architectural details
- `GETTING_STARTED_SOUNDSPACES.md` for dataset setup
- `README.md` for project overview
