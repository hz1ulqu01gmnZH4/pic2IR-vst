# Project Structure

```
pic2IR-vst/
├── README.md                          # Main project overview
├── CLAUDE.md                          # Development guide for Claude Code
├── PROJECT_STRUCTURE.md               # This file
├── .gitignore                         # Git ignore patterns
│
├── train_baseline_model.py            # Main training script
├── explore_soundspaces_data.py        # Dataset exploration tool
│
├── scripts/                           # Setup and download scripts
│   ├── setup_soundspaces.sh           # Full SoundSpaces setup
│   ├── setup_pilot_uv.sh              # Quick pilot setup with uv
│   ├── download_soundspaces_data.sh   # Matterport3D data download
│   └── download_replica_data.sh       # Replica data download (no approval)
│
├── docs/                              # Documentation
│   ├── GETTING_STARTED_SOUNDSPACES.md # Detailed SoundSpaces setup
│   ├── DATASETS.md                    # Complete dataset catalog
│   ├── DATASET_OPTIONS.md             # Replica vs Matterport3D comparison
│   ├── MATTERPORT3D_DOWNLOAD_GUIDE.md # Matterport3D download instructions
│   ├── LICENSE_INFO.md                # Comprehensive licensing guide
│   ├── VST3_MIT_LICENSE_UPDATE.md     # VST3 license change announcement
│   ├── NEXT_STEPS.md                  # Immediate action items
│   │
│   ├── PILOT_README.md                # Pilot usage guide
│   ├── PILOT_SETUP_COMPLETE.md        # Pilot quick start
│   ├── PILOT_RESULTS_REPORT.md        # Pilot test results and analysis
│   ├── pilot_baseline_hunyuan.py      # Pilot testing script
│   └── create_test_image.py           # Test image generator
│
├── data/                              # Datasets (gitignored)
│   └── scene_datasets/
│       ├── mp3d/                      # Matterport3D scenes
│       └── replica/                   # Replica scenes
│
├── sound-spaces/                      # SoundSpaces repo (gitignored)
│   └── data/
│       ├── sounds/mp3d/               # RIR audio files
│       └── metadata/mp3d/             # Scene metadata
│
├── models/                            # Model checkpoints (gitignored)
│   └── best_model.pth
│
├── outputs/                           # Training outputs (gitignored)
├── pilot_output/                      # Pilot test outputs (gitignored)
├── sample_images/                     # Test images (gitignored)
│
├── .venv/                             # Virtual environment (gitignored)
├── cache/                             # Cache files (gitignored)
└── pdfs/                              # Research papers
```

## Key Files

### Essential
- **README.md**: Start here for project overview and quick start
- **CLAUDE.md**: Development guide for working with this codebase
- **train_baseline_model.py**: Main training script (currently placeholder dataset)
- **explore_soundspaces_data.py**: Verify and visualize SoundSpaces data

### Setup Scripts (scripts/)
- **setup_soundspaces.sh**: Complete environment setup (old approach)
- **setup_pilot_uv.sh**: Quick pilot setup with `uv` (recommended)
- **download_replica_data.sh**: Download Replica dataset (no approval needed)
- **download_soundspaces_data.sh**: Download Matterport3D data (requires approval)

### Pilot Testing (docs/)
- **pilot_baseline_hunyuan.py**: Test baseline + HunyuanWorld-Mirror integration
- **create_test_image.py**: Generate synthetic room images for testing
- **PILOT_RESULTS_REPORT.md**: Complete pilot test analysis and findings

### Documentation (docs/)
- **GETTING_STARTED_SOUNDSPACES.md**: Detailed dataset setup guide
- **DATASET_OPTIONS.md**: Choose between Replica and Matterport3D
- **NEXT_STEPS.md**: Immediate actionable tasks

## Quick Start

```bash
# 1. Setup environment
uv venv && source .venv/bin/activate
uv pip install torch torchvision matplotlib soundfile opencv-python

# 2. Run pilot test
python docs/create_test_image.py
python docs/pilot_baseline_hunyuan.py --test-suite

# 3. Download dataset (choose one)
scripts/download_replica_data.sh           # Start immediately
# OR
scripts/download_soundspaces_data.sh       # After Matterport3D approval

# 4. Explore dataset
python explore_soundspaces_data.py

# 5. Train model
python train_baseline_model.py --batch-size 8 --epochs 50
```

## File Size Categories

**Small** (commit to git):
- Source code (*.py)
- Documentation (*.md)
- Shell scripts (*.sh)
- Configuration files

**Large** (gitignored):
- Datasets (data/, sound-spaces/)
- Model checkpoints (models/*.pth)
- Generated outputs (pilot_output/, outputs/)
- Virtual environments (.venv/)
- Cache (cache/, *.cache)

## Development Workflow

1. **Setup**: Run setup scripts
2. **Pilot**: Test architecture with synthetic data
3. **Dataset**: Download and prepare SoundSpaces
4. **Training**: Train baseline model
5. **Evaluation**: Assess quality and optimize
6. **Integration**: Add HunyuanWorld-Mirror
7. **VST**: Implement plugin (future phase)

## Notes

- All large files are gitignored to keep repository lightweight
- Generated outputs are reproducible by running scripts
- Virtual environments should be recreated per machine
- Datasets must be downloaded separately (see README.md)
