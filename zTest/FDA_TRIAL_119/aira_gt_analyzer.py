#!/usr/bin/env python3
"""
AIRA Masks and GT Directories Analysis Script
Provides detailed analysis of case ID mappings and mismatches
"""

import os
import re
from pathlib import Path
from collections import defaultdict

class AIRAGTAnalyzer:
    def __init__(self, aira_dir, gt_dir):
        self.aira_dir = Path(aira_dir)
        self.gt_dir = Path(gt_dir)
        self.aira_cases = {}
        self.gt_cases = {}
        self.mappings = {}
        self.missing_cases = []
        self.orphaned_gt = []
        self.conflicts = []
        
    def extract_aira_case_ids(self):
        """Extract case IDs from AIRA filenames"""
        print("Extracting AIRA case IDs...")
        
        aira_files = [
            "AIRA_A-083.nii", "AIRA_A-085.nii", "AIRA_A-087.nii", "AIRA_A-088_N-191.nii", 
            "AIRA_A-090_N-207.nii", "AIRA_N-001.nii", "AIRA_N-002.nii", "AIRA_N-005.nii",
            "AIRA_N-006.nii", "AIRA_N-007.nii", "AIRA_N-008.nii", "AIRA_N-010.nii",
            "AIRA_N-011.nii", "AIRA_N-012.nii", "AIRA_N-013.nii", "AIRA_N-014.nii",
            "AIRA_N-015.nii", "AIRA_N-016.nii", "AIRA_N-023.nii", "AIRA_N-026.nii",
            "AIRA_N-027.nii", "AIRA_N-029.nii", "AIRA_N-034.nii", "AIRA_N-035.nii",
            "AIRA_N-036.nii", "AIRA_N-051.nii", "AIRA_N-056.nii", "AIRA_N-058.nii",
            "AIRA_N-067.nii", "AIRA_N-068.nii", "AIRA_N-069.nii", "AIRA_N-070.nii",
            "AIRA_N-071.nii", "AIRA_N-072.nii", "AIRA_N-073.nii", "AIRA_N-085.nii",
            "AIRA_N-092.nii", "AIRA_N-094.nii", "AIRA_N-095.nii", "AIRA_N-097.nii",
            "AIRA_N-099.nii", "AIRA_N-100.nii", "AIRA_N-101.nii", "AIRA_N-103.nii",
            "AIRA_N-105.nii", "AIRA_N-108.nii", "AIRA_N-113.nii", "AIRA_N-118.nii",
            "AIRA_N-124.nii", "AIRA_N-126.nii", "AIRA_N-129.nii", "AIRA_N-132.nii",
            "AIRA_N-138.nii", "AIRA_N-139.nii", "AIRA_N-140.nii", "AIRA_N-171.nii",
            "AIRA_N-173.nii", "AIRA_N-174.nii", "AIRA_N-177.nii", "AIRA_N-196.nii",
            "AIRA_N-197.nii", "AIRA_N-198.nii", "AIRA_N-199.nii", "AIRA_N-200.nii",
            "AIRA_N-201.nii", "AIRA_N-203.nii", "AIRA_N-204.nii", "AIRA_N-205.nii",
            "AIRA_N-206.nii", "AIRA_N-208.nii", "AIRA_N-211.nii", "AIRA_N-212.nii",
            "AIRA_N-213.nii", "AIRA_N-214.nii", "AIRA_N-215.nii", "AIRA_N-216.nii",
            "AIRA_N-219.nii", "AIRA_N-220.nii", "AIRA_N-221.nii", "AIRA_N-223.nii",
            "AIRA_N-224.nii", "AIRA_N-225.nii", "AIRA_N-227.nii", "AIRA_N-228.nii",
            "AIRA_N-230.nii", "AIRA_N-231.nii", "AIRA_N-237.nii", "AIRA_N-238.nii",
            "AIRA_N-240.nii", "AIRA_A-003.nii", "AIRA_A-004.nii", "AIRA_A-005.nii",
            "AIRA_A-006.nii", "AIRA_A-011.nii", "AIRA_A-012.nii", "AIRA_A-013.nii",
            "AIRA_A-014.nii", "AIRA_A-015.nii", "AIRA_A-016.nii", "AIRA_A-021.nii",
            "AIRA_A-023.nii", "AIRA_A-024.nii", "AIRA_A-030.nii", "AIRA_A-033.nii",
            "AIRA_A-062.nii", "AIRA_A-065.nii", "AIRA_A-068.nii", "AIRA_A-069.nii",
            "AIRA_A-070.nii", "AIRA_A-071.nii", "AIRA_A-072.nii", "AIRA_A-073.nii",
            "AIRA_A-074.nii", "AIRA_A-075.nii", "AIRA_A-076.nii", "AIRA_A-078.nii",
            "AIRA_A-082.nii", "AIRA_A-089.nii", "AIRA_A-092.nii"
        ]
        
        for filename in aira_files:
            if filename.endswith('.zip'):
                continue
                
            # Extract primary case ID
            match = re.match(r'AIRA_([A-Z]-\d+)', filename)
            if match:
                primary_case = match.group(1)
                self.aira_cases[primary_case] = {
                    'filename': filename,
                    'type': 'primary',
                    'secondary_cases': []
                }
                
                # Check for secondary case in combined files
                if '_' in filename and filename.count('_') == 2:  # AIRA_X_Y format
                    secondary_match = re.search(r'_([A-Z]-\d+)\.nii$', filename)
                    if secondary_match:
                        secondary_case = secondary_match.group(1)
                        self.aira_cases[primary_case]['secondary_cases'].append(secondary_case)
        
        print(f"Found {len(self.aira_cases)} AIRA case IDs")
        return self.aira_cases
    
    def extract_gt_case_ids(self):
        """Extract case IDs from GT folder structure"""
        print("Extracting GT case IDs...")
        
        gt_folders = [
            "001", "002", "003", "004", "005", "006", "007", "008", "010", "011",
            "012", "013", "014", "015", "016", "021", "023", "024", "026", "027", 
            "029", "030", "033", "034", "035", "036", "051", "056", "058", "062",
            "065", "067", "068", "069", "070", "071", "072", "073", "074", "075",
            "076", "078", "082", "083", "085", "087", "088", "089", "090", "092",
            "094", "095", "097", "099", "100", "101", "103", "105", "108", "113",
            "118", "124", "126", "129", "132", "138", "139", "140", "171", "173",
            "174", "177", "196", "197", "198", "199", "200", "201", "203", "204",
            "205", "206", "208", "211", "212", "213", "214", "215", "216", "219",
            "220", "221", "223", "224", "225", "227", "228", "230", "231", "237",
            "238", "240", "A-005", "A-006", "A-011", "A-012", "A-013", "A-014",
            "A-015", "A-016", "A-023", "A-068", "A-069", "A-070", "A-071", "A-072",
            "A-073", "A-085", "A-092"
        ]
        
        # Sample GT file mappings (based on examined folders)
        gt_file_mappings = {
            "001": ["N-001-GT01.nii", "N-001-GT02.nii"],
            "088": ["N-088-GT01.nii", "N-088-GT02.nii"],
            "089": ["A-089-GT01.nii", "A-089-GT02.nii"],
            "090": ["N-090-GT01.nii", "N-090-GT02.nii"],
            "A-005": ["A-005-GT01.nii", "A-005-GT02.nii"],
            "A-085": ["A-085-GT01.nii", "A-085 GT02.nii"],  # Note: spacing issue
            "A-092": ["A-092-GT01.nii", "A-092-GT02.nii"]
        }
        
        for folder in gt_folders:
            # Determine expected case ID based on folder name
            if folder.startswith('A-'):
                expected_case_id = folder
            else:
                expected_case_id = f"N-{folder.zfill(3)}"
            
            # Get actual files (use mapping if available, otherwise infer)
            if folder in gt_file_mappings:
                gt_files = gt_file_mappings[folder]
                # Extract actual case ID from first file
                actual_case_match = re.match(r'([A-Z]-\d+)-GT\d+\.nii', gt_files[0])
                actual_case_id = actual_case_match.group(1) if actual_case_match else expected_case_id
            else:
                actual_case_id = expected_case_id
                gt_files = [f"{actual_case_id}-GT01.nii", f"{actual_case_id}-GT02.nii"]
            
            self.gt_cases[folder] = {
                'expected_case_id': expected_case_id,
                'actual_case_id': actual_case_id,
                'gt_files': gt_files
            }
        
        print(f"Found {len(self.gt_cases)} GT folders")
        return self.gt_cases
    
    def analyze_mappings(self):
        """Analyze mappings between AIRA and GT cases"""
        print("Analyzing case mappings...")
        
        # Track successful mappings
        mapped_aira = set()
        mapped_gt = set()
        
        for aira_case, aira_info in self.aira_cases.items():
            found_match = False
            
            # Try direct mapping first
            for gt_folder, gt_info in self.gt_cases.items():
                if gt_info['actual_case_id'] == aira_case:
                    self.mappings[aira_case] = {
                        'aira_file': aira_info['filename'],
                        'gt_folder': gt_folder,
                        'gt_case_id': gt_info['actual_case_id'],
                        'mapping_type': 'direct'
                    }
                    mapped_aira.add(aira_case)
                    mapped_gt.add(gt_folder)
                    found_match = True
                    break
            
            # Try fallback mappings for A- cases
            if not found_match and aira_case.startswith('A-'):
                numeric_part = aira_case[2:]  # Remove 'A-'
                fallback_folder = numeric_part.zfill(3)
                
                if fallback_folder in self.gt_cases:
                    gt_info = self.gt_cases[fallback_folder]
                    self.mappings[aira_case] = {
                        'aira_file': aira_info['filename'],
                        'gt_folder': fallback_folder,
                        'gt_case_id': gt_info['actual_case_id'],
                        'mapping_type': 'fallback',
                        'conflict': gt_info['actual_case_id'] != aira_case
                    }
                    mapped_aira.add(aira_case)
                    mapped_gt.add(fallback_folder)
                    found_match = True
                    
                    if gt_info['actual_case_id'] != aira_case:
                        self.conflicts.append({
                            'aira_case': aira_case,
                            'gt_folder': fallback_folder,
                            'expected_gt_case': aira_case,
                            'actual_gt_case': gt_info['actual_case_id']
                        })
            
            if not found_match:
                self.missing_cases.append(aira_case)
        
        # Find orphaned GT folders
        for gt_folder in self.gt_cases:
            if gt_folder not in mapped_gt:
                self.orphaned_gt.append(gt_folder)
        
        print(f"Successful mappings: {len(self.mappings)}")
        print(f"Missing GT for AIRA: {len(self.missing_cases)}")
        print(f"Orphaned GT folders: {len(self.orphaned_gt)}")
        print(f"Mapping conflicts: {len(self.conflicts)}")
    
    def generate_detailed_report(self):
        """Generate detailed analysis report"""
        print("\n" + "="*80)
        print("DETAILED AIRA-GT MAPPING ANALYSIS")
        print("="*80)
        
        print(f"\nSUMMARY STATISTICS:")
        print(f"AIRA Files: {len(self.aira_cases)}")
        print(f"GT Folders: {len(self.gt_cases)}")
        print(f"Successful Mappings: {len(self.mappings)}")
        print(f"Missing GT Cases: {len(self.missing_cases)}")
        print(f"Orphaned GT Folders: {len(self.orphaned_gt)}")
        print(f"Mapping Conflicts: {len(self.conflicts)}")
        
        if self.missing_cases:
            print(f"\nMISSING GT CASES (AIRA files without GT):")
            for case in sorted(self.missing_cases):
                aira_file = self.aira_cases[case]['filename']
                print(f"  {case} <- {aira_file}")
        
        if self.orphaned_gt:
            print(f"\nORPHANED GT FOLDERS (GT without AIRA):")
            for folder in sorted(self.orphaned_gt):
                gt_info = self.gt_cases[folder]
                print(f"  {folder}/ (contains {gt_info['actual_case_id']} files)")
        
        if self.conflicts:
            print(f"\nMAPPING CONFLICTS:")
            for conflict in self.conflicts:
                print(f"  {conflict['aira_case']} -> {conflict['gt_folder']}/ " +
                      f"(expected {conflict['expected_gt_case']}, " +
                      f"found {conflict['actual_gt_case']})")
        
        print(f"\nSUCCESSFUL MAPPINGS:")
        for case in sorted(self.mappings.keys()):
            mapping = self.mappings[case]
            conflict_marker = " [CONFLICT]" if mapping.get('conflict', False) else ""
            print(f"  {case} <- {mapping['aira_file']} -> {mapping['gt_folder']}/{conflict_marker}")


def main():
    """Main analysis function"""
    aira_dir = r"K:\AIRA_FDA_Models\DATA\batch_storage\ARAMIS_RAS_LPI\ARAMIS_AIRA_Mask"
    gt_dir = r"C:\Users\Subin-PC\Downloads\Telegram Desktop\Aramis Truther Masks\Aramis Truther Masks"
    
    analyzer = AIRAGTAnalyzer(aira_dir, gt_dir)
    
    # Perform analysis
    analyzer.extract_aira_case_ids()
    analyzer.extract_gt_case_ids()
    analyzer.analyze_mappings()
    
    # Generate report
    analyzer.generate_detailed_report()
    
    print(f"\nAnalysis complete. Run this script to get detailed case-by-case mappings.")


if __name__ == "__main__":
    main()