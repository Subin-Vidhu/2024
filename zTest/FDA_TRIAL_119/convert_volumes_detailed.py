#!/usr/bin/env python3
"""
Volume Conversion and Detailed Report Generator
================================================

This script reads the Hausdorff distances Excel file and creates a new detailed
report showing volumes in both mm³ and cm³/ml with additional analysis.

Usage:
    python convert_volumes_detailed.py

Output:
    Creates a new Excel file with detailed volume information in both units
"""

import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime
from glob import glob

# ============================================================================
# CONFIGURATION
# ============================================================================

# Directory with results
RESULTS_DIR = r'D:\2024\zTest\FDA_TRIAL_119\results\hausdorff_distances'

# ============================================================================
# CONVERSION FUNCTIONS
# ============================================================================

def mm3_to_cm3(mm3_value):
    """Convert mm³ to cm³ (divide by 1000)."""
    if pd.isna(mm3_value):
        return np.nan
    return mm3_value / 1000.0

def mm3_to_ml(mm3_value):
    """Convert mm³ to ml (divide by 1000) - same as cm³."""
    return mm3_to_cm3(mm3_value)

# ============================================================================
# PROCESSING FUNCTIONS
# ============================================================================

def find_latest_excel():
    """Find the latest Hausdorff_Distances Excel file."""
    pattern = os.path.join(RESULTS_DIR, 'Hausdorff_Distances_*.xlsx')
    files = glob(pattern)
    
    if not files:
        return None
    
    # Sort by modification time, return latest
    latest = max(files, key=os.path.getmtime)
    return latest

def process_volume_sheet(excel_file, sheet_name):
    """
    Process a volume sheet and add cm³/ml columns.
    
    Parameters:
    -----------
    excel_file : str
        Path to Excel file
    sheet_name : str
        Sheet name to process
    
    Returns:
    --------
    df : pd.DataFrame
        Processed dataframe with volume conversions
    """
    try:
        df = pd.read_excel(excel_file, sheet_name=sheet_name)
    except:
        print(f"⚠️  Could not read sheet: {sheet_name}")
        return None
    
    # Check if sheet has volume columns
    volume_cols = [col for col in df.columns if 'Volume_mm3' in col or 'volume_mm3' in col.lower()]
    
    if not volume_cols:
        return df
    
    # Create expanded dataframe with conversions
    result_df = df.copy()
    
    for vol_col in volume_cols:
        # Create cm³/ml equivalents
        cm3_col = vol_col.replace('_mm3', '_cm3') if '_mm3' in vol_col else vol_col + '_cm3'
        ml_col = vol_col.replace('_mm3', '_ml') if '_mm3' in vol_col else vol_col + '_ml'
        
        # Convert
        result_df[cm3_col] = result_df[vol_col].apply(mm3_to_cm3)
        result_df[ml_col] = result_df[vol_col].apply(mm3_to_ml)
    
    return result_df

def create_detailed_volume_report(excel_file):
    """
    Create a detailed volume report with both mm³ and cm³/ml.
    
    Parameters:
    -----------
    excel_file : str
        Path to Hausdorff distances Excel file
    
    Returns:
    --------
    output_file : str
        Path to new detailed volume report Excel file
    """
    
    print(f"📖 Reading: {os.path.basename(excel_file)}")
    
    # Sheet to process (the one with volumes)
    sheet_name = 'AIRA_vs_Larger_GT'
    
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
    
    if df.empty:
        print(f"⚠️  Sheet '{sheet_name}' is empty")
        return None
    
    # Create expanded dataframe with both units
    result_rows = []
    
    for idx, row in df.iterrows():
        patient = row.get('Patient', '')
        organ = row.get('Organ', '')
        gt_selected = row.get('GT_Selected', '')
        
        # Get volume values
        aira_vol_mm3 = pd.to_numeric(row.get('AIRA_Volume_mm3'), errors='coerce')
        gt01_vol_mm3 = pd.to_numeric(row.get('GT01_Volume_mm3'), errors='coerce')
        gt02_vol_mm3 = pd.to_numeric(row.get('GT02_Volume_mm3'), errors='coerce')
        selected_vol_mm3 = pd.to_numeric(row.get('Selected_GT_Volume_mm3'), errors='coerce')
        
        # Get HD values
        hd_mm = pd.to_numeric(row.get('HD_mm'), errors='coerce')
        hd95_mm = pd.to_numeric(row.get('HD95_mm'), errors='coerce')
        
        # Create detailed row with both units
        detailed_row = {
            'Patient': patient,
            'Organ': organ,
            'GT_Selected': gt_selected,
            'Message': row.get('Message', ''),
            '---AIRA_Volume---': '',
            'AIRA_Volume_mm3': aira_vol_mm3,
            'AIRA_Volume_cm3': mm3_to_cm3(aira_vol_mm3),
            'AIRA_Volume_ml': mm3_to_ml(aira_vol_mm3),
            '---GT01_Volume---': '',
            'GT01_Volume_mm3': gt01_vol_mm3,
            'GT01_Volume_cm3': mm3_to_cm3(gt01_vol_mm3),
            'GT01_Volume_ml': mm3_to_ml(gt01_vol_mm3),
            '---GT02_Volume---': '',
            'GT02_Volume_mm3': gt02_vol_mm3,
            'GT02_Volume_cm3': mm3_to_cm3(gt02_vol_mm3),
            'GT02_Volume_ml': mm3_to_ml(gt02_vol_mm3),
            '---Selected_GT_Volume---': '',
            'Selected_GT_Volume_mm3': selected_vol_mm3,
            'Selected_GT_Volume_cm3': mm3_to_cm3(selected_vol_mm3),
            'Selected_GT_Volume_ml': mm3_to_ml(selected_vol_mm3),
            '---HD_Metrics---': '',
            'HD_mm': hd_mm,
            'HD95_mm': hd95_mm,
            'AIRA_File': row.get('AIRA_File', ''),
        }
        
        result_rows.append(detailed_row)
    
    result_df = pd.DataFrame(result_rows)
    
    # Create output file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_filename = f"Volume_Detailed_Report_{timestamp}.xlsx"
    output_path = os.path.join(RESULTS_DIR, output_filename)
    
    # Write to Excel with formatting
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        result_df.to_excel(writer, sheet_name='Detailed_Volumes', index=False)
        
        # Get workbook and worksheet
        workbook = writer.book
        worksheet = writer.sheets['Detailed_Volumes']
        
        # Auto-width columns
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width
        
        # Create summary statistics sheet
        create_summary_stats_sheet(writer, result_df)
    
    return output_path, result_df

def create_summary_stats_sheet(writer, df):
    """Add summary statistics sheet to workbook."""
    
    stats_rows = []
    
    for organ in ['Right Kidney', 'Left Kidney']:
        organ_df = df[df['Organ'] == organ]
        
        if organ_df.empty:
            continue
        
        # AIRA volumes
        aira_mm3 = pd.to_numeric(organ_df['AIRA_Volume_mm3'], errors='coerce').dropna()
        aira_cm3 = pd.to_numeric(organ_df['AIRA_Volume_cm3'], errors='coerce').dropna()
        
        # GT volumes
        selected_mm3 = pd.to_numeric(organ_df['Selected_GT_Volume_mm3'], errors='coerce').dropna()
        selected_cm3 = pd.to_numeric(organ_df['Selected_GT_Volume_cm3'], errors='coerce').dropna()
        
        # HD metrics
        hd_mm = pd.to_numeric(organ_df['HD_mm'], errors='coerce').dropna()
        hd95_mm = pd.to_numeric(organ_df['HD95_mm'], errors='coerce').dropna()
        
        # Volume differences
        if len(aira_mm3) > 0 and len(selected_mm3) > 0:
            aira_vals = aira_mm3.values
            selected_vals = selected_mm3.values
            diff_mm3 = aira_vals - selected_vals
            diff_cm3 = diff_mm3 / 1000.0
            pct_diff = (diff_mm3 / selected_vals) * 100
        
        # AIRA Statistics
        stats_rows.append({
            'Organ': organ,
            'Metric': 'AIRA Volume',
            'Unit': 'mm³',
            'Count': len(aira_mm3),
            'Mean': aira_mm3.mean() if len(aira_mm3) > 0 else np.nan,
            'Median': aira_mm3.median() if len(aira_mm3) > 0 else np.nan,
            'Std': aira_mm3.std() if len(aira_mm3) > 0 else np.nan,
            'Min': aira_mm3.min() if len(aira_mm3) > 0 else np.nan,
            'Max': aira_mm3.max() if len(aira_mm3) > 0 else np.nan,
        })
        
        stats_rows.append({
            'Organ': organ,
            'Metric': 'AIRA Volume',
            'Unit': 'cm³/ml',
            'Count': len(aira_cm3),
            'Mean': aira_cm3.mean() if len(aira_cm3) > 0 else np.nan,
            'Median': aira_cm3.median() if len(aira_cm3) > 0 else np.nan,
            'Std': aira_cm3.std() if len(aira_cm3) > 0 else np.nan,
            'Min': aira_cm3.min() if len(aira_cm3) > 0 else np.nan,
            'Max': aira_cm3.max() if len(aira_cm3) > 0 else np.nan,
        })
        
        # Selected GT Statistics
        stats_rows.append({
            'Organ': organ,
            'Metric': 'Selected GT Volume',
            'Unit': 'mm³',
            'Count': len(selected_mm3),
            'Mean': selected_mm3.mean() if len(selected_mm3) > 0 else np.nan,
            'Median': selected_mm3.median() if len(selected_mm3) > 0 else np.nan,
            'Std': selected_mm3.std() if len(selected_mm3) > 0 else np.nan,
            'Min': selected_mm3.min() if len(selected_mm3) > 0 else np.nan,
            'Max': selected_mm3.max() if len(selected_mm3) > 0 else np.nan,
        })
        
        stats_rows.append({
            'Organ': organ,
            'Metric': 'Selected GT Volume',
            'Unit': 'cm³/ml',
            'Count': len(selected_cm3),
            'Mean': selected_cm3.mean() if len(selected_cm3) > 0 else np.nan,
            'Median': selected_cm3.median() if len(selected_cm3) > 0 else np.nan,
            'Std': selected_cm3.std() if len(selected_cm3) > 0 else np.nan,
            'Min': selected_cm3.min() if len(selected_cm3) > 0 else np.nan,
            'Max': selected_cm3.max() if len(selected_cm3) > 0 else np.nan,
        })
        
        # Volume Difference Statistics
        if len(aira_mm3) > 0 and len(selected_mm3) > 0:
            aira_vals = aira_mm3.values
            selected_vals = selected_mm3.values
            diff_mm3 = aira_vals - selected_vals
            diff_cm3 = diff_mm3 / 1000.0
            pct_diff = (diff_mm3 / selected_vals) * 100
            
            stats_rows.append({
                'Organ': organ,
                'Metric': 'Volume Difference (AIRA - GT)',
                'Unit': 'mm³',
                'Count': len(diff_mm3),
                'Mean': np.mean(diff_mm3),
                'Median': np.median(diff_mm3),
                'Std': np.std(diff_mm3),
                'Min': np.min(diff_mm3),
                'Max': np.max(diff_mm3),
            })
            
            stats_rows.append({
                'Organ': organ,
                'Metric': 'Volume Difference (AIRA - GT)',
                'Unit': 'cm³',
                'Count': len(diff_cm3),
                'Mean': np.mean(diff_cm3),
                'Median': np.median(diff_cm3),
                'Std': np.std(diff_cm3),
                'Min': np.min(diff_cm3),
                'Max': np.max(diff_cm3),
            })
            
            stats_rows.append({
                'Organ': organ,
                'Metric': 'Volume Difference %',
                'Unit': '%',
                'Count': len(pct_diff),
                'Mean': np.mean(pct_diff),
                'Median': np.median(pct_diff),
                'Std': np.std(pct_diff),
                'Min': np.min(pct_diff),
                'Max': np.max(pct_diff),
            })
        
        # HD Metrics
        stats_rows.append({
            'Organ': organ,
            'Metric': 'Hausdorff Distance (HD)',
            'Unit': 'mm',
            'Count': len(hd_mm),
            'Mean': hd_mm.mean() if len(hd_mm) > 0 else np.nan,
            'Median': hd_mm.median() if len(hd_mm) > 0 else np.nan,
            'Std': hd_mm.std() if len(hd_mm) > 0 else np.nan,
            'Min': hd_mm.min() if len(hd_mm) > 0 else np.nan,
            'Max': hd_mm.max() if len(hd_mm) > 0 else np.nan,
        })
        
        stats_rows.append({
            'Organ': organ,
            'Metric': 'HD 95th Percentile',
            'Unit': 'mm',
            'Count': len(hd95_mm),
            'Mean': hd95_mm.mean() if len(hd95_mm) > 0 else np.nan,
            'Median': hd95_mm.median() if len(hd95_mm) > 0 else np.nan,
            'Std': hd95_mm.std() if len(hd95_mm) > 0 else np.nan,
            'Min': hd95_mm.min() if len(hd95_mm) > 0 else np.nan,
            'Max': hd95_mm.max() if len(hd95_mm) > 0 else np.nan,
        })
    
    stats_df = pd.DataFrame(stats_rows)
    stats_df.to_excel(writer, sheet_name='Summary_Statistics', index=False)

# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """Main function."""
    print("=" * 80)
    print("VOLUME DETAILED REPORT GENERATOR")
    print("=" * 80)
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Find latest Excel file
    excel_file = find_latest_excel()
    
    if not excel_file:
        print(f"❌ No Hausdorff distances Excel file found in: {RESULTS_DIR}")
        return
    
    print(f"✓ Found latest results: {os.path.basename(excel_file)}")
    print()
    
    # Create detailed report
    print("📊 Creating detailed volume report...")
    result = create_detailed_volume_report(excel_file)
    
    if result is None:
        print("❌ Failed to create report")
        return
    
    output_path, result_df = result
    
    print(f"✓ Report created: {os.path.basename(output_path)}")
    print()
    
    # Print summary
    print("📈 Report Summary:")
    print(f"  Total rows: {len(result_df)}")
    print(f"  Right Kidneys: {len(result_df[result_df['Organ'] == 'Right Kidney'])}")
    print(f"  Left Kidneys: {len(result_df[result_df['Organ'] == 'Left Kidney'])}")
    print()
    
    # Print volume range examples
    for organ in ['Right Kidney', 'Left Kidney']:
        organ_df = result_df[result_df['Organ'] == organ]
        aira_cm3 = pd.to_numeric(organ_df['AIRA_Volume_cm3'], errors='coerce').dropna()
        gt_cm3 = pd.to_numeric(organ_df['Selected_GT_Volume_cm3'], errors='coerce').dropna()
        
        if len(aira_cm3) > 0:
            print(f"  {organ}:")
            print(f"    AIRA Volume Range: {aira_cm3.min():.1f} - {aira_cm3.max():.1f} cm³ (mean: {aira_cm3.mean():.1f})")
            print(f"    GT Volume Range:   {gt_cm3.min():.1f} - {gt_cm3.max():.1f} cm³ (mean: {gt_cm3.mean():.1f})")
    
    print()
    print("=" * 80)
    print("✅ REPORT COMPLETE")
    print("=" * 80)
    print()
    print(f"Output file: {output_path}")
    print("  Sheet 1: Detailed_Volumes (all volumes in both mm³ and cm³/ml)")
    print("  Sheet 2: Summary_Statistics (comprehensive statistics for all metrics)")

if __name__ == "__main__":
    main()
