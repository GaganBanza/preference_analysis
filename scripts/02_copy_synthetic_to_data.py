#!/usr/bin/env python3
"""
Copy Synthetic Data to Main Data Directory
Moves generated synthetic preference files to data/ directory
"""

import shutil
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))

SYNTHETIC_DIR = Path(__file__).parent.parent / 'data' / 'synthetic'
DATA_DIR = Path(__file__).parent.parent / 'data'

def copy_synthetic_files():
    """Copy synthetic files to main data directory"""
    
    if not SYNTHETIC_DIR.exists():
        print(f"✗ Synthetic data directory not found: {SYNTHETIC_DIR}")
        print("Run scripts/05_generate_synthetic_data.py first")
        return 1
    
    json_files = list(SYNTHETIC_DIR.glob('*.json'))
    
    if not json_files:
        print(f"✗ No JSON files found in {SYNTHETIC_DIR}")
        return 1
    
    print(f"Found {len(json_files)} synthetic preference files")
    print(f"Copying to {DATA_DIR}...\n")
    
    copied = 0
    for json_file in json_files:
        dest = DATA_DIR / json_file.name
        shutil.copy2(json_file, dest)
        print(f"✓ Copied {json_file.name}")
        copied += 1
    
    print(f"\n✓ Copied {copied} files to {DATA_DIR}")
    print("\nFiles are ready to load into BigQuery!")
    return 0

if __name__ == "__main__":
    sys.exit(copy_synthetic_files())

