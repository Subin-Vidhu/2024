#!/usr/bin/env python3
"""
Check Orientation of All NIfTI Files in a Flat Folder
======================================================
Scans ALL .nii / .nii.gz files directly in a single folder
(not subfolders) and reports their orientation, shape, and dtype.

Usage: Set FOLDER_PATH below and run.

Author: Medical AI Validation Team
Date: 2026-02-25
"""

import os
import glob
import nibabel as nib
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# CONFIGURATION - SET YOUR FOLDER PATH HERE
# ============================================================================

FOLDER_PATH = r"K:\AIRA_FDA_Models\DATA\batch_storage\ARAMIS_RAS_LPI\ARAMIS_AIRA_Mask"  # <-- change this

# File pattern to match (use "*.nii" for .nii only, or "*.nii*" for both)
FILE_PATTERN = "*.nii"

# ============================================================================
# FUNCTIONS
# ============================================================================

def get_orientation_string(img):
    """Get orientation string from NIfTI image."""
    try:
        orientation = nib.orientations.aff2axcodes(img.affine)
        return ''.join(orientation)
    except Exception as e:
        return f"Error: {e}"

def check_flat_folder_orientations(folder_path, file_pattern):
    print("=" * 80)
    print("ORIENTATION CHECK - FLAT FOLDER")
    print("=" * 80)
    print(f"Folder: {folder_path}")
    print(f"Pattern: {file_pattern}")
    print("=" * 80)

    if not os.path.exists(folder_path):
        print(f"❌ ERROR: Folder does not exist: {folder_path}")
        return

    # Find all matching files
    search_pattern = os.path.join(folder_path, file_pattern)
    files = sorted(glob.glob(search_pattern))

    # Also check .nii.gz
    if file_pattern == "*.nii":
        files += sorted(glob.glob(os.path.join(folder_path, "*.nii.gz")))
        files = sorted(set(files))

    print(f"\n🔍 Found {len(files)} NIfTI file(s)\n")

    if not files:
        print("No files found. Check your FOLDER_PATH and FILE_PATTERN.")
        return

    orientations = []
    results = []

    print(f"{'Filename':<45} {'Orientation':<12} {'Shape':<22} {'Dtype':<10} Status")
    print("-" * 100)

    for file_path in files:
        filename = os.path.basename(file_path)
        try:
            img = nib.load(file_path)
            orientation = get_orientation_string(img)
            shape = str(img.shape)
            dtype = str(img.get_data_dtype())
            status = "✓"
            orientations.append(orientation)
        except Exception as e:
            orientation = "N/A"
            shape = "N/A"
            dtype = "N/A"
            status = f"✗ {str(e)[:30]}"

        print(f"{filename:<45} {orientation:<12} {shape:<22} {dtype:<10} {status}")
        results.append((filename, orientation, shape, dtype, status))

    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total files: {len(files)}")
    print(f"Successfully loaded: {len(orientations)}")

    if orientations:
        orientation_counts = Counter(orientations)
        print(f"\nOrientation distribution:")
        for orientation, count in orientation_counts.most_common():
            pct = (count / len(orientations)) * 100
            print(f"  {orientation}: {count} file(s) ({pct:.1f}%)")

        if len(orientation_counts) == 1:
            print(f"\n✅ All files have consistent orientation: {list(orientation_counts.keys())[0]}")
        else:
            print(f"\n⚠️  WARNING: Mixed orientations detected!")

    print("\n" + "=" * 80)
    print("✅ CHECK COMPLETED")
    print("=" * 80)

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    check_flat_folder_orientations(FOLDER_PATH, FILE_PATTERN)
