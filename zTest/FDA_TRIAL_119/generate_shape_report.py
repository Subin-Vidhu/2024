"""
generate_shape_report.py
Reads Part 0 (Section A + B) from Case_Prefix_Reference_Report.md,
loads each AIRA / GT01 / GT02 .nii file via nibabel, and writes
a Shape_Report.md in the same folder with the shape of every file.
"""

import re
import os
import nibabel as nib
from pathlib import Path

# ── Paths ────────────────────────────────────────────────────────────────────
AIRA_ROOT = Path(r"K:\AIRA_FDA_Models\DATA\batch_storage\ARAMIS_RAS_LPI\ARAMIS_AIRA_Mask")
GT_ROOT   = Path(r"C:\Users\Subin-PC\Downloads\Telegram Desktop\Aramis Truther Masks\Aramis Truther Masks")
REF_MD    = Path(r"d:\2024\zTest\FDA_TRIAL_119\Case_Prefix_Reference_Report.md")
OUT_MD    = Path(r"d:\2024\zTest\FDA_TRIAL_119\Shape_Report.md")

# ── Parse Part 0 table rows ──────────────────────────────────────────────────
# Matches lines like:
#   | 1 | `AIRA_A-003.nii` | `003/` | `A-003-GT01.nii` | `A-003-GT02.nii` | A→A | ✅ Clean |
ROW_RE = re.compile(
    r"^\|\s*\d+\s*\|"                     # | # |
    r"\s*`([^`]+)`[^|]*\|"               # AIRA file
    r"\s*`([^`]+)`[^|]*\|"               # GT folder
    r"\s*`([^`]+)`[^|]*\|"               # GT01 file
    r"\s*`([^`]+)`[^|]*\|"               # GT02 file
    r"\s*([^|]+)\|"                       # Prefix Match
    r"\s*([^|]+)\|"                       # GT02 Naming
)

def get_shape(filepath: Path) -> str:
    if not filepath.exists():
        return "❌ NOT FOUND"
    try:
        img = nib.load(str(filepath))
        return str(img.shape)
    except Exception as e:
        return f"❌ ERROR: {e}"

def parse_rows(md_path: Path):
    """Return list of (aira_file, gt_folder, gt01_file, gt02_file, prefix_match, gt02_naming)."""
    rows = []
    in_section_a = False
    in_section_b = False

    with open(md_path, encoding="utf-8") as f:
        for line in f:
            if "Section A" in line:
                in_section_a = True
                in_section_b = False
                continue
            if "Section B" in line:
                in_section_a = False
                in_section_b = True
                continue
            if "Section C" in line:
                break  # done with A and B

            if in_section_a or in_section_b:
                m = ROW_RE.match(line)
                if m:
                    aira_file    = m.group(1).strip()
                    gt_folder    = m.group(2).strip().rstrip("/")
                    gt01_file    = m.group(3).strip()
                    gt02_file    = m.group(4).strip()
                    prefix_match = m.group(5).strip()
                    gt02_naming  = m.group(6).strip()
                    rows.append((aira_file, gt_folder, gt01_file, gt02_file,
                                 prefix_match, gt02_naming))
    return rows

def build_table(rows, section_label):
    lines = []
    lines.append(f"### {section_label}")
    lines.append("")
    lines.append("| # | AIRA File | AIRA Shape | GT Folder | GT01 File | GT01 Shape | GT02 File | GT02 Shape |")
    lines.append("|---|-----------|------------|-----------|-----------|------------|-----------|------------|")

    for i, (aira_file, gt_folder, gt01_file, gt02_file, prefix_match, gt02_naming) in enumerate(rows, 1):
        aira_path = AIRA_ROOT / aira_file
        gt01_path = GT_ROOT   / gt_folder / gt01_file
        gt02_path = GT_ROOT   / gt_folder / gt02_file

        aira_shape = get_shape(aira_path)
        gt01_shape = get_shape(gt01_path)
        gt02_shape = get_shape(gt02_path)

        lines.append(
            f"| {i} | `{aira_file}` | `{aira_shape}` | `{gt_folder}/` "
            f"| `{gt01_file}` | `{gt01_shape}` "
            f"| `{gt02_file}` | `{gt02_shape}` |"
        )

        print(f"  [{i:3d}] {aira_file:35s}  AIRA:{aira_shape}  GT1:{gt01_shape}  GT2:{gt02_shape}")

    return lines

def main():
    print("Parsing reference report …")
    all_rows = parse_rows(REF_MD)
    print(f"  → {len(all_rows)} cases found")

    # Split A (rows where AIRA file starts with AIRA_A-) vs B (AIRA_N-)
    section_a = [(r) for r in all_rows if r[0].startswith("AIRA_A-")]
    section_b = [(r) for r in all_rows if r[0].startswith("AIRA_N-")]

    print(f"\nSection A — {len(section_a)} cases")
    lines_a = build_table(section_a, f"Section A — A-prefix AIRA Cases ({len(section_a)} files)")

    print(f"\nSection B — {len(section_b)} cases")
    lines_b = build_table(section_b, f"Section B — N-prefix AIRA Cases ({len(section_b)} files)")

    # ── Write output MD ───────────────────────────────────────────────────────
    md_lines = [
        "# Shape Report — FDA Trial 119",
        "## NIfTI Volume Shapes: AIRA vs GT01 vs GT02",
        "",
        "**Generated:** 2026-02-27  ",
        f"**AIRA Root:** `{AIRA_ROOT}`  ",
        f"**GT Root:** `{GT_ROOT}`",
        "",
        "---",
        "",
    ]
    md_lines += lines_a
    md_lines += ["", "---", ""]
    md_lines += lines_b
    md_lines += ["", "---", ""]
    md_lines += [
        "## Summary",
        "",
        f"| | Count |",
        f"|---|---|",
        f"| Total cases parsed | {len(all_rows)} |",
        f"| Section A (A-prefix) | {len(section_a)} |",
        f"| Section B (N-prefix) | {len(section_b)} |",
        "",
        "> `❌ NOT FOUND` = file path does not exist on disk  ",
        "> `❌ ERROR` = file exists but nibabel could not read it  ",
    ]

    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"\n✅ Shape report written → {OUT_MD}")

if __name__ == "__main__":
    main()
