#!/usr/bin/env python3
"""
Baseline Image-to-IR Model Training Script
Trains a ResNet18 + GRU model to generate impulse responses from images
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import transforms, models
import numpy as np
from pathlib import Path
import argparse
from tqdm import tqdm

# Placeholder for dataset (will implement based on GETTING_STARTED_SOUNDSPACES.md)
class SoundSpacesDataset(torch.utils.data.Dataset):
    """
    TODO: Implement full dataset loader
    See GETTING_STARTED_SOUNDSPACES.md for details
    """
    def __init__(self, soundspaces_root, mp3d_root, split='train', max_ir_length=96000):
        self.soundspaces_root = Path(soundspaces_root)
        self.mp3d_root = Path(mp3d_root)
        self.split = split
        self.max_ir_length = max_ir_length

        # TODO: Load samples
        self.samples = []

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        # TODO: Implement actual loading
        # For now, return dummy data for testing
        image = torch.randn(3, 224, 224)
        ir = torch.randn(self.max_ir_length)
        metadata = {'scene_id': 'dummy', 'sample_rate': 48000}
        return image, ir, metadata


class Image2IRModel(nn.Module):
    """
    Baseline model: ResNet18 encoder + GRU decoder
    """
    def __init__(self, ir_length=96000, latent_dim=512, hidden_dim=32, num_layers=2):
        super().__init__()

        self.ir_length = ir_length
        self.latent_dim = latent_dim
        self.hidden_dim = hidden_dim

        # Encoder: ResNet18 (pretrained on ImageNet)
        resnet = models.resnet18(pretrained=True)
        # Remove final FC layer
        self.encoder = nn.Sequential(*list(resnet.children())[:-1])

        # Reduce ResNet output to latent dimension
        self.encoder_fc = nn.Linear(512, latent_dim)

        # Decoder: GRU for sequential IR generation
        self.gru = nn.GRU(
            input_size=latent_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True
        )

        # Output layer: GRU hidden state to IR sample
        self.output_fc = nn.Linear(hidden_dim, 1)

        # Chunk size for generation (process IR in chunks)
        self.chunk_size = 1024  # Generate 1024 samples at a time

    def forward(self, images):
        """
        Args:
            images: (batch, 3, 224, 224)
        Returns:
            irs: (batch, ir_length)
        """
        batch_size = images.size(0)

        # Encode image to latent vector
        features = self.encoder(images)  # (batch, 512, 1, 1)
        features = features.view(batch_size, -1)  # (batch, 512)
        latent = self.encoder_fc(features)  # (batch, latent_dim)

        # Generate IR in chunks
        num_chunks = self.ir_length // self.chunk_size
        ir_chunks = []

        # Initialize hidden state
        h = torch.zeros(self.gru.num_layers, batch_size, self.hidden_dim).to(images.device)

        for i in range(num_chunks):
            # Repeat latent vector for each sample in chunk
            chunk_input = latent.unsqueeze(1).repeat(1, self.chunk_size, 1)  # (batch, chunk_size, latent_dim)

            # Generate chunk with GRU
            chunk_output, h = self.gru(chunk_input, h)  # (batch, chunk_size, hidden_dim)

            # Convert to IR samples
            chunk_ir = self.output_fc(chunk_output)  # (batch, chunk_size, 1)
            chunk_ir = chunk_ir.squeeze(-1)  # (batch, chunk_size)

            ir_chunks.append(chunk_ir)

        # Concatenate all chunks
        irs = torch.cat(ir_chunks, dim=1)  # (batch, ir_length)

        return irs


def train_epoch(model, dataloader, criterion, optimizer, device):
    """Train for one epoch"""
    model.train()
    total_loss = 0

    pbar = tqdm(dataloader, desc="Training")
    for images, target_irs, metadata in pbar:
        images = images.to(device)
        target_irs = target_irs.to(device)

        # Forward pass
        predicted_irs = model(images)

        # Calculate loss
        loss = criterion(predicted_irs, target_irs)

        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()
        pbar.set_postfix({'loss': loss.item()})

    return total_loss / len(dataloader)


def validate(model, dataloader, criterion, device):
    """Validate the model"""
    model.eval()
    total_loss = 0

    with torch.no_grad():
        for images, target_irs, metadata in tqdm(dataloader, desc="Validating"):
            images = images.to(device)
            target_irs = target_irs.to(device)

            predicted_irs = model(images)
            loss = criterion(predicted_irs, target_irs)

            total_loss += loss.item()

    return total_loss / len(dataloader)


def main(args):
    """Main training function"""
    print("="*50)
    print("Image-to-IR Baseline Model Training")
    print("="*50)
    print()

    # Device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")

    # Transforms
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                           std=[0.229, 0.224, 0.225])
    ])

    # Datasets
    print("\nCreating datasets...")
    train_dataset = SoundSpacesDataset(
        soundspaces_root=args.soundspaces_root,
        mp3d_root=args.mp3d_root,
        split='train',
        max_ir_length=args.ir_length
    )

    val_dataset = SoundSpacesDataset(
        soundspaces_root=args.soundspaces_root,
        mp3d_root=args.mp3d_root,
        split='val',
        max_ir_length=args.ir_length
    )

    print(f"Train samples: {len(train_dataset)}")
    print(f"Val samples: {len(val_dataset)}")

    # Dataloaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=args.batch_size,
        shuffle=True,
        num_workers=args.num_workers,
        pin_memory=True
    )

    val_loader = DataLoader(
        val_dataset,
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=args.num_workers,
        pin_memory=True
    )

    # Model
    print("\nCreating model...")
    model = Image2IRModel(
        ir_length=args.ir_length,
        latent_dim=args.latent_dim,
        hidden_dim=args.hidden_dim,
        num_layers=args.num_layers
    ).to(device)

    # Count parameters
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"Total parameters: {total_params:,}")
    print(f"Trainable parameters: {trainable_params:,}")

    # Loss and optimizer
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=args.lr)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', patience=5, factor=0.5)

    # Training loop
    print("\nStarting training...")
    best_val_loss = float('inf')

    for epoch in range(args.epochs):
        print(f"\nEpoch {epoch+1}/{args.epochs}")

        # Train
        train_loss = train_epoch(model, train_loader, criterion, optimizer, device)

        # Validate
        val_loss = validate(model, val_loader, criterion, device)

        # Scheduler step
        scheduler.step(val_loss)

        print(f"Train Loss: {train_loss:.6f}")
        print(f"Val Loss: {val_loss:.6f}")

        # Save best model
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            save_path = Path(args.output_dir) / 'best_model.pth'
            save_path.parent.mkdir(parents=True, exist_ok=True)
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_loss': val_loss,
            }, save_path)
            print(f"✓ Saved best model to {save_path}")

    print("\n" + "="*50)
    print("Training Complete!")
    print("="*50)
    print(f"Best validation loss: {best_val_loss:.6f}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Train Image-to-IR model')

    # Data
    parser.add_argument('--soundspaces-root', type=str, default='./sound-spaces',
                       help='Path to SoundSpaces root directory')
    parser.add_argument('--mp3d-root', type=str, default='./data/scene_datasets/mp3d',
                       help='Path to Matterport3D root directory')

    # Model
    parser.add_argument('--ir-length', type=int, default=96000,
                       help='Length of impulse response (samples)')
    parser.add_argument('--latent-dim', type=int, default=512,
                       help='Latent dimension')
    parser.add_argument('--hidden-dim', type=int, default=32,
                       help='GRU hidden dimension')
    parser.add_argument('--num-layers', type=int, default=2,
                       help='Number of GRU layers')

    # Training
    parser.add_argument('--batch-size', type=int, default=8,
                       help='Batch size')
    parser.add_argument('--epochs', type=int, default=50,
                       help='Number of epochs')
    parser.add_argument('--lr', type=float, default=1e-4,
                       help='Learning rate')
    parser.add_argument('--num-workers', type=int, default=4,
                       help='Number of data loading workers')

    # Output
    parser.add_argument('--output-dir', type=str, default='./models',
                       help='Output directory for saved models')

    args = parser.parse_args()

    main(args)
