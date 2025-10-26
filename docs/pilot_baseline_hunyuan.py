#!/usr/bin/env python3
"""
Pilot Script: Baseline Model + HunyuanWorld-Mirror Quality Assessment

Tests:
1. HunyuanWorld-Mirror for depth/geometry extraction from room images
2. Minimal baseline model (ResNet18 + GRU) for image → IR generation
3. Quality visualization and comparison

Usage:
    python pilot_baseline_hunyuan.py --image path/to/room_image.jpg
    python pilot_baseline_hunyuan.py --test-suite  # Run on multiple test images
"""

import torch
import torch.nn as nn
from torchvision import models, transforms
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import argparse
import os
from pathlib import Path
import soundfile as sf
import time

# Check for optional dependencies
try:
    from huggingface_hub import hf_hub_download
    HUNYUAN_AVAILABLE = True
except ImportError:
    HUNYUAN_AVAILABLE = False
    print("⚠️  huggingface_hub not available. Install with: pip install huggingface_hub")

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    print("⚠️  opencv-python not available. Install with: pip install opencv-python")


class MinimalImage2IR(nn.Module):
    """
    Minimal baseline model for testing: Image → IR
    Simplified version of the full model in train_baseline_model.py
    """
    def __init__(self, ir_length=48000, latent_dim=256, hidden_dim=16):
        super().__init__()

        self.ir_length = ir_length
        self.latent_dim = latent_dim
        self.hidden_dim = hidden_dim

        # Lightweight encoder: ResNet18 (pretrained)
        resnet = models.resnet18(pretrained=True)
        self.encoder = nn.Sequential(*list(resnet.children())[:-1])

        # Reduce to latent dimension
        self.encoder_fc = nn.Linear(512, latent_dim)

        # Lightweight decoder: Single-layer GRU
        self.gru = nn.GRU(
            input_size=latent_dim,
            hidden_size=hidden_dim,
            num_layers=1,
            batch_first=True
        )

        # Output projection
        self.output_fc = nn.Linear(hidden_dim, 1)

        # Generate in chunks for efficiency
        self.chunk_size = 512

    def forward(self, images):
        """
        Args:
            images: (batch, 3, 224, 224)
        Returns:
            irs: (batch, ir_length)
        """
        batch_size = images.size(0)

        # Encode image
        features = self.encoder(images)
        features = features.view(batch_size, -1)
        latent = torch.tanh(self.encoder_fc(features))  # Normalize latent

        # Generate IR in chunks
        num_chunks = self.ir_length // self.chunk_size
        ir_chunks = []

        h = torch.zeros(1, batch_size, self.hidden_dim).to(images.device)

        for i in range(num_chunks):
            # Chunk input
            chunk_input = latent.unsqueeze(1).repeat(1, self.chunk_size, 1)

            # Generate chunk
            chunk_output, h = self.gru(chunk_input, h)
            chunk_ir = self.output_fc(chunk_output).squeeze(-1)

            # Apply exponential decay (realistic IR characteristic)
            decay = torch.exp(-torch.linspace(0, 3, self.chunk_size).to(images.device) * (i + 1))
            chunk_ir = chunk_ir * decay.unsqueeze(0)

            ir_chunks.append(chunk_ir)

        # Concatenate
        irs = torch.cat(ir_chunks, dim=1)

        # Normalize
        irs = irs / (torch.max(torch.abs(irs), dim=1, keepdim=True)[0] + 1e-8)

        return irs


class HunyuanMirrorWrapper:
    """
    Wrapper for HunyuanWorld-Mirror model
    Handles depth estimation, surface normals, and point cloud generation
    """
    def __init__(self):
        self.model = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

    def load_model(self):
        """Load HunyuanWorld-Mirror from Hugging Face"""
        if not HUNYUAN_AVAILABLE:
            print("⚠️  huggingface_hub not available - using fallback depth estimation")
            print("    Install for real HunyuanWorld-Mirror: uv pip install huggingface_hub transformers")
            print()
            return False  # Indicates fallback mode

        print("Loading HunyuanWorld-Mirror...")
        print("⚠️  Note: This is a placeholder - actual model integration pending")
        print("    For now, using traditional depth estimation as fallback")

        # TODO: Actual HunyuanWorld-Mirror integration
        # from transformers import AutoModel
        # self.model = AutoModel.from_pretrained("tencent/HunyuanWorld-Mirror")
        # self.model.to(self.device)
        # self.model.eval()

        return False  # Indicates fallback mode

    def estimate_depth(self, image):
        """
        Estimate depth from image

        Args:
            image: PIL Image or numpy array
        Returns:
            depth_map: (H, W) numpy array
        """
        if self.model is None:
            # Fallback: Simple depth estimation using edge detection
            print("Using fallback depth estimation (edge-based proxy)")

            img_array = np.array(image.convert('L'))

            if CV2_AVAILABLE:
                # Use Sobel edge detection as depth proxy
                sobel_x = cv2.Sobel(img_array, cv2.CV_64F, 1, 0, ksize=5)
                sobel_y = cv2.Sobel(img_array, cv2.CV_64F, 0, 1, ksize=5)
                edges = np.sqrt(sobel_x**2 + sobel_y**2)

                # Invert: edges = close, no edges = far
                depth = 1.0 - (edges / (edges.max() + 1e-8))

                # Smooth
                depth = cv2.GaussianBlur(depth, (15, 15), 0)
            else:
                # Very basic fallback
                depth = np.random.rand(*img_array.shape) * 0.5 + 0.5

            return depth

        # TODO: Actual HunyuanWorld-Mirror inference
        # with torch.no_grad():
        #     outputs = self.model(image)
        #     depth = outputs['depth'].cpu().numpy()
        # return depth

    def estimate_normals(self, depth_map):
        """
        Estimate surface normals from depth map

        Args:
            depth_map: (H, W) numpy array
        Returns:
            normals: (H, W, 3) numpy array
        """
        if not CV2_AVAILABLE:
            # Return dummy normals
            h, w = depth_map.shape
            normals = np.zeros((h, w, 3))
            normals[:, :, 2] = 1.0  # All pointing up
            return normals

        # Compute gradients
        zy, zx = np.gradient(depth_map)

        # Normal vectors: (-dz/dx, -dz/dy, 1)
        normals = np.dstack((-zx, -zy, np.ones_like(depth_map)))

        # Normalize
        n = np.linalg.norm(normals, axis=2, keepdims=True)
        normals = normals / (n + 1e-8)

        return normals


def load_test_image(image_path):
    """Load and preprocess image"""
    image = Image.open(image_path).convert('RGB')

    # For visualization
    image_display = np.array(image)

    # For model
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                           std=[0.229, 0.224, 0.225])
    ])

    image_tensor = transform(image).unsqueeze(0)

    return image, image_tensor, image_display


def calculate_rt60(ir, sample_rate=48000):
    """
    Calculate approximate RT60 (reverberation time)

    Args:
        ir: Impulse response (1D numpy array)
        sample_rate: Sample rate in Hz
    Returns:
        rt60: Reverberation time in seconds
    """
    # Calculate energy decay curve
    energy = np.cumsum(ir[::-1]**2)[::-1]
    energy_db = 10 * np.log10(energy / energy[0] + 1e-10)

    # Find -60dB point
    try:
        rt60_idx = np.where(energy_db < -60)[0][0]
        rt60 = rt60_idx / sample_rate
    except:
        rt60 = len(ir) / sample_rate  # Full length if doesn't reach -60dB

    return rt60


def visualize_results(image_display, depth_map, normals, ir, output_dir):
    """Create comprehensive visualization of all outputs"""

    fig = plt.figure(figsize=(16, 10))

    # Original image
    ax1 = plt.subplot(2, 3, 1)
    ax1.imshow(image_display)
    ax1.set_title("Input Image", fontsize=12, fontweight='bold')
    ax1.axis('off')

    # Depth map
    ax2 = plt.subplot(2, 3, 2)
    depth_plot = ax2.imshow(depth_map, cmap='plasma')
    ax2.set_title("Depth Map (HunyuanWorld-Mirror)", fontsize=12, fontweight='bold')
    ax2.axis('off')
    plt.colorbar(depth_plot, ax=ax2, fraction=0.046, pad=0.04)

    # Surface normals (as RGB)
    ax3 = plt.subplot(2, 3, 3)
    # Convert normals from [-1,1] to [0,1] for visualization
    normals_rgb = (normals + 1) / 2
    ax3.imshow(normals_rgb)
    ax3.set_title("Surface Normals", fontsize=12, fontweight='bold')
    ax3.axis('off')

    # IR waveform
    ax4 = plt.subplot(2, 3, 4)
    time_axis = np.arange(len(ir)) / 48000
    ax4.plot(time_axis, ir, linewidth=0.5, color='#2E86AB')
    ax4.set_title("Generated Impulse Response", fontsize=12, fontweight='bold')
    ax4.set_xlabel("Time (s)")
    ax4.set_ylabel("Amplitude")
    ax4.grid(True, alpha=0.3)
    ax4.set_xlim([0, time_axis[-1]])

    # IR energy decay
    ax5 = plt.subplot(2, 3, 5)
    energy = np.cumsum(ir[::-1]**2)[::-1]
    energy_db = 10 * np.log10(energy / energy[0] + 1e-10)
    ax5.plot(time_axis, energy_db, linewidth=1.5, color='#A23B72')
    rt60 = calculate_rt60(ir)
    ax5.axhline(y=-60, color='r', linestyle='--', alpha=0.7, label='-60dB')
    ax5.set_title(f"Energy Decay (RT60 ≈ {rt60:.2f}s)", fontsize=12, fontweight='bold')
    ax5.set_xlabel("Time (s)")
    ax5.set_ylabel("Energy (dB)")
    ax5.grid(True, alpha=0.3)
    ax5.legend()
    ax5.set_ylim([-80, 5])

    # IR spectrogram
    ax6 = plt.subplot(2, 3, 6)
    ax6.specgram(ir, Fs=48000, NFFT=1024, noverlap=512, cmap='viridis')
    ax6.set_title("IR Spectrogram", fontsize=12, fontweight='bold')
    ax6.set_xlabel("Time (s)")
    ax6.set_ylabel("Frequency (Hz)")

    plt.tight_layout()

    # Save
    output_path = os.path.join(output_dir, "pilot_results.png")
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"✓ Saved visualization to {output_path}")

    return output_path


def run_pilot(image_path, output_dir='pilot_output'):
    """
    Run complete pilot test

    Args:
        image_path: Path to room image
        output_dir: Directory to save outputs
    """
    print("="*60)
    print("PILOT: Baseline Model + HunyuanWorld-Mirror")
    print("="*60)
    print()

    # Create output directory
    os.makedirs(output_dir, exist_ok=True)

    # Device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Device: {device}")
    print()

    # ========== STEP 1: Load Image ==========
    print("Step 1: Loading image...")
    image, image_tensor, image_display = load_test_image(image_path)
    image_tensor = image_tensor.to(device)
    print(f"✓ Image loaded: {image.size}")
    print()

    # ========== STEP 2: HunyuanWorld-Mirror Depth/Geometry ==========
    print("Step 2: Extracting depth and geometry (HunyuanWorld-Mirror)...")
    start_time = time.time()

    hunyuan = HunyuanMirrorWrapper()
    hunyuan.load_model()

    # Estimate depth
    depth_map = hunyuan.estimate_depth(image)

    # Estimate normals
    normals = hunyuan.estimate_normals(depth_map)

    depth_time = time.time() - start_time
    print(f"✓ Depth map shape: {depth_map.shape}")
    print(f"✓ Surface normals shape: {normals.shape}")
    print(f"✓ Depth estimation time: {depth_time:.2f}s")
    print()

    # ========== STEP 3: Baseline Model IR Generation ==========
    print("Step 3: Generating impulse response (Baseline Model)...")
    start_time = time.time()

    # Create minimal model
    model = MinimalImage2IR(ir_length=48000, latent_dim=256, hidden_dim=16)
    model.to(device)
    model.eval()

    # Count parameters
    total_params = sum(p.numel() for p in model.parameters())
    print(f"Model parameters: {total_params:,}")

    # Generate IR
    with torch.no_grad():
        ir_tensor = model(image_tensor)

    ir = ir_tensor.cpu().numpy()[0]
    ir_time = time.time() - start_time

    print(f"✓ IR length: {len(ir)} samples ({len(ir)/48000:.2f}s at 48kHz)")
    print(f"✓ IR generation time: {ir_time:.2f}s")
    print()

    # ========== STEP 4: Analyze IR Quality ==========
    print("Step 4: Analyzing IR quality...")

    rt60 = calculate_rt60(ir, 48000)
    peak_amplitude = np.max(np.abs(ir))
    rms = np.sqrt(np.mean(ir**2))

    print(f"RT60: {rt60:.3f}s")
    print(f"Peak amplitude: {peak_amplitude:.4f}")
    print(f"RMS: {rms:.4f}")
    print()

    # ========== STEP 5: Save Outputs ==========
    print("Step 5: Saving outputs...")

    # Save IR as WAV
    ir_path = os.path.join(output_dir, "generated_ir.wav")
    sf.write(ir_path, ir, 48000)
    print(f"✓ Saved IR to {ir_path}")

    # Save depth map
    depth_path = os.path.join(output_dir, "depth_map.npy")
    np.save(depth_path, depth_map)
    print(f"✓ Saved depth map to {depth_path}")

    # Save normals
    normals_path = os.path.join(output_dir, "surface_normals.npy")
    np.save(normals_path, normals)
    print(f"✓ Saved surface normals to {normals_path}")

    # ========== STEP 6: Visualize ==========
    print()
    print("Step 6: Creating visualization...")
    viz_path = visualize_results(image_display, depth_map, normals, ir, output_dir)

    # ========== Summary ==========
    print()
    print("="*60)
    print("PILOT COMPLETE")
    print("="*60)
    print(f"Total time: {depth_time + ir_time:.2f}s")
    print(f"  - Depth estimation: {depth_time:.2f}s")
    print(f"  - IR generation: {ir_time:.2f}s")
    print()
    print(f"Outputs saved to: {output_dir}/")
    print(f"  - Visualization: {viz_path}")
    print(f"  - IR audio: {ir_path}")
    print(f"  - Depth map: {depth_path}")
    print(f"  - Surface normals: {normals_path}")
    print()
    print("Next steps:")
    print("1. Listen to generated_ir.wav to assess quality")
    print("2. Examine pilot_results.png for visual assessment")
    print("3. Compare with real IRs from SoundSpaces dataset")
    print()

    return {
        'ir': ir,
        'depth_map': depth_map,
        'normals': normals,
        'rt60': rt60,
        'depth_time': depth_time,
        'ir_time': ir_time
    }


def download_sample_images():
    """Download sample room images for testing"""
    print("Downloading sample room images...")

    # Create sample images directory
    os.makedirs('sample_images', exist_ok=True)

    # For now, create placeholder instructions
    print()
    print("Sample images needed! Options:")
    print("1. Use your own room photos")
    print("2. Download from:")
    print("   - Unsplash: https://unsplash.com/s/photos/room-interior")
    print("   - Pexels: https://www.pexels.com/search/room/")
    print("3. Use images from SoundSpaces dataset (after download)")
    print()
    print("Save images to: ./sample_images/")
    print()


def main():
    parser = argparse.ArgumentParser(description='Pilot: Baseline + HunyuanWorld-Mirror')
    parser.add_argument('--image', type=str, help='Path to room image')
    parser.add_argument('--test-suite', action='store_true',
                       help='Run on multiple test images from sample_images/')
    parser.add_argument('--download-samples', action='store_true',
                       help='Instructions to download sample images')
    parser.add_argument('--output-dir', type=str, default='pilot_output',
                       help='Output directory')

    args = parser.parse_args()

    if args.download_samples:
        download_sample_images()
        return

    if args.test_suite:
        # Run on all images in sample_images/
        sample_dir = Path('sample_images')
        if not sample_dir.exists():
            print("No sample_images/ directory found!")
            print("Run with --download-samples for instructions")
            return

        image_files = list(sample_dir.glob('*.jpg')) + list(sample_dir.glob('*.png'))

        if not image_files:
            print("No images found in sample_images/")
            return

        print(f"Found {len(image_files)} images")
        print()

        for i, img_path in enumerate(image_files):
            print(f"\n{'='*60}")
            print(f"Testing image {i+1}/{len(image_files)}: {img_path.name}")
            print(f"{'='*60}\n")

            output_subdir = os.path.join(args.output_dir, img_path.stem)
            run_pilot(str(img_path), output_subdir)

    elif args.image:
        # Run on single image
        run_pilot(args.image, args.output_dir)

    else:
        print("Usage:")
        print("  python pilot_baseline_hunyuan.py --image path/to/room.jpg")
        print("  python pilot_baseline_hunyuan.py --test-suite")
        print("  python pilot_baseline_hunyuan.py --download-samples")


if __name__ == '__main__':
    main()
