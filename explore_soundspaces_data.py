#!/usr/bin/env python3
"""
Explore SoundSpaces dataset structure and content
Run this after downloading SoundSpaces audio data
"""

import os
import json
import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt
from pathlib import Path

# Paths
SOUNDSPACES_ROOT = Path("./sound-spaces")
SOUNDS_DIR = SOUNDSPACES_ROOT / "data/sounds/mp3d"
METADATA_DIR = SOUNDSPACES_ROOT / "data/metadata/mp3d"

def check_installation():
    """Check if SoundSpaces data is installed"""
    print("="*50)
    print("Checking SoundSpaces Installation")
    print("="*50)
    print()

    checks = {
        "SoundSpaces repo": SOUNDSPACES_ROOT.exists(),
        "Sounds directory": SOUNDS_DIR.exists(),
        "Metadata directory": METADATA_DIR.exists(),
    }

    all_ok = True
    for name, exists in checks.items():
        status = "✓" if exists else "✗"
        print(f"{status} {name}")
        if not exists:
            all_ok = False

    print()

    if not all_ok:
        print("⚠️  Missing components!")
        print("Run: ./download_soundspaces_data.sh")
        return False

    return True

def explore_scenes():
    """List and explore available scenes"""
    print("="*50)
    print("Available Scenes")
    print("="*50)
    print()

    if not SOUNDS_DIR.exists():
        print("Sounds directory not found!")
        return []

    scenes = sorted([d.name for d in SOUNDS_DIR.iterdir() if d.is_dir()])

    print(f"Total scenes: {len(scenes)}")
    print(f"First 10 scenes:")
    for i, scene in enumerate(scenes[:10], 1):
        print(f"  {i}. {scene}")

    if len(scenes) > 10:
        print(f"  ... and {len(scenes) - 10} more")

    print()
    return scenes

def analyze_scene(scene_id):
    """Analyze a single scene in detail"""
    print("="*50)
    print(f"Analyzing Scene: {scene_id}")
    print("="*50)
    print()

    scene_dir = SOUNDS_DIR / scene_id
    metadata_file = METADATA_DIR / f"{scene_id}.json"

    # Count RIR files
    rir_files = list(scene_dir.glob("*.wav"))
    print(f"RIR files: {len(rir_files)}")

    # Load metadata if available
    if metadata_file.exists():
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
        print(f"Metadata keys: {list(metadata.keys())}")
    else:
        print("No metadata file found")
        metadata = None

    # Analyze first RIR
    if rir_files:
        print()
        print("Analyzing first RIR:")
        rir_path = rir_files[0]
        print(f"File: {rir_path.name}")

        # Load RIR
        rir, sr = sf.read(str(rir_path))
        print(f"Sample rate: {sr} Hz")
        print(f"Duration: {len(rir)/sr:.2f} seconds")
        print(f"Samples: {len(rir)}")
        print(f"Shape: {rir.shape}")
        print(f"Min amplitude: {rir.min():.6f}")
        print(f"Max amplitude: {rir.max():.6f}")

        # Calculate RT60 (approximate)
        energy = np.cumsum(rir[::-1]**2)[::-1]
        energy_db = 10 * np.log10(energy / energy[0] + 1e-10)

        # Find time when energy drops by 60 dB
        try:
            rt60_idx = np.where(energy_db < -60)[0][0]
            rt60 = rt60_idx / sr
            print(f"Approximate RT60: {rt60:.2f} seconds")
        except:
            print("RT60: Could not calculate")

        return rir, sr, rir_path

    return None, None, None

def visualize_rir(rir, sr, save_path="rir_visualization.png"):
    """Visualize a room impulse response"""
    print()
    print("Creating visualization...")

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    # Time domain
    time = np.arange(len(rir)) / sr
    axes[0, 0].plot(time, rir, linewidth=0.5)
    axes[0, 0].set_title("Time Domain")
    axes[0, 0].set_xlabel("Time (s)")
    axes[0, 0].set_ylabel("Amplitude")
    axes[0, 0].grid(True, alpha=0.3)

    # Energy decay
    energy = np.cumsum(rir[::-1]**2)[::-1]
    energy_db = 10 * np.log10(energy / energy[0] + 1e-10)
    axes[0, 1].plot(time, energy_db)
    axes[0, 1].set_title("Energy Decay Curve")
    axes[0, 1].set_xlabel("Time (s)")
    axes[0, 1].set_ylabel("Energy (dB)")
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].set_ylim([-80, 5])

    # Spectrogram
    axes[1, 0].specgram(rir, Fs=sr, NFFT=1024, noverlap=512, cmap='viridis')
    axes[1, 0].set_title("Spectrogram")
    axes[1, 0].set_xlabel("Time (s)")
    axes[1, 0].set_ylabel("Frequency (Hz)")

    # Frequency response
    freq_response = np.fft.rfft(rir)
    freq_axis = np.fft.rfftfreq(len(rir), 1/sr)
    magnitude_db = 20 * np.log10(np.abs(freq_response) + 1e-10)
    axes[1, 1].semilogx(freq_axis[1:], magnitude_db[1:])
    axes[1, 1].set_title("Frequency Response")
    axes[1, 1].set_xlabel("Frequency (Hz)")
    axes[1, 1].set_ylabel("Magnitude (dB)")
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].set_xlim([20, sr/2])

    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print(f"✓ Saved visualization to {save_path}")

    # Also show if in interactive environment
    try:
        plt.show()
    except:
        pass

def get_dataset_statistics():
    """Calculate overall dataset statistics"""
    print()
    print("="*50)
    print("Dataset Statistics")
    print("="*50)
    print()

    scenes = list(SOUNDS_DIR.iterdir())
    total_rirs = 0
    total_duration = 0
    sample_rates = set()

    print("Counting RIRs across all scenes...")
    for scene in scenes:
        if scene.is_dir():
            rirs = list(scene.glob("*.wav"))
            total_rirs += len(rirs)

            # Sample a few to get statistics
            if rirs and len(sample_rates) < 5:
                rir, sr = sf.read(str(rirs[0]))
                sample_rates.add(sr)
                total_duration += len(rir) / sr

    print(f"Total scenes: {len(scenes)}")
    print(f"Total RIRs: {total_rirs}")
    print(f"Sample rates: {sample_rates}")
    print(f"Average duration (sampled): {total_duration / min(len(scenes), 10):.2f} seconds")

    # Estimate total size
    total_size_gb = sum(f.stat().st_size for f in SOUNDS_DIR.rglob("*.wav")) / (1024**3)
    print(f"Total disk usage: {total_size_gb:.2f} GB")

def main():
    """Main exploration function"""
    print()
    print("SoundSpaces Dataset Explorer")
    print()

    # Check installation
    if not check_installation():
        return

    # Explore scenes
    scenes = explore_scenes()

    if not scenes:
        print("No scenes found!")
        return

    # Analyze first scene in detail
    print()
    first_scene = scenes[0]
    rir, sr, rir_path = analyze_scene(first_scene)

    # Visualize
    if rir is not None:
        visualize_rir(rir, sr)

    # Dataset statistics
    get_dataset_statistics()

    print()
    print("="*50)
    print("Exploration Complete!")
    print("="*50)
    print()
    print("Next steps:")
    print("1. Register for Matterport3D (if not done):")
    print("   https://niessner.github.io/Matterport/")
    print()
    print("2. Once approved, download Matterport3D scenes")
    print()
    print("3. Start implementing the PyTorch dataset loader:")
    print("   See GETTING_STARTED_SOUNDSPACES.md")
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExploration interrupted by user")
    except Exception as e:
        print(f"\n\nError: {e}")
        print("\nMake sure you've installed dependencies:")
        print("  pip install numpy soundfile matplotlib")
