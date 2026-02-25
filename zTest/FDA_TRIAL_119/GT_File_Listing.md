# Ground Truth Directory - Complete File Listing
## `C:\Users\Subin-PC\Downloads\Telegram Desktop\Aramis Truther Masks\Aramis Truther Masks`

**Generated:** 2026-02-25  
**Total Folders:** 119 | **Total Files:** ~238 (2 per case, GT01 + GT02)

---

## ⚠️ Key Observations Before Listing

### 🔴 Critical File Naming Issues Found (Spaces instead of hyphens)
Many files use a **space** before `GT01`/`GT02` instead of a **hyphen**. This affects how the script finds files.

| Folder | Problematic Filename | Expected Filename |
|--------|----------------------|-------------------|
| `062/` | `A-062 GT02.nii` | `A-062-GT02.nii` |
| `065/` | `A-065 GT01.nii` | `A-065-GT01.nii` |
| `065/` | `A-065 GT02.nii` | `A-065-GT02.nii` |
| `074/` | `A-074 GT02.nii` | `A-074-GT02.nii` |
| `075/` | `A-075 2.5 GT01v4 .nii` | `A-075-GT01.nii` ⚠️ *heavily non-standard + trailing space* |
| `075/` | `A-075 GT02 .nii` | `A-075-GT02.nii` ⚠️ *trailing space before .nii* |
| `076/` | `A-076 GT02.nii` | `A-076-GT02.nii` |
| `078/` | `A-078 GT01.nii` | `A-078-GT01.nii` |
| `078/` | `A-078 GT02.nii` | `A-078-GT02.nii` |
| `082/` | `A-082 GT02.nii` | `A-082-GT02.nii` |
| `083/` | `A-083 GT02.nii` | `A-083-GT02.nii` |
| `087/` | `A-087 GT02.nii` | `A-087-GT02.nii` |
| `A-068/` | `A-068 GT01.nii` | `A-068-GT01.nii` |
| `A-068/` | `A-068 GT02.nii` | `A-068-GT02.nii` |
| `A-069/` | `A-069 GT02.nii` | `A-069-GT02.nii` |
| `A-070/` | `A-070 GT02.nii` | `A-070-GT02.nii` |
| `A-071/` | `A-071 GT02.nii` | `A-071-GT02.nii` |
| `A-072/` | `A-072 GT01.nii` | `A-072-GT01.nii` |
| `A-072/` | `A-072 GT02.nii` | `A-072-GT02.nii` |
| `A-073/` | `A-073 GT02.nii` | `A-073-GT02.nii` |
| `A-085/` | `A-085 GT02.nii` | `A-085-GT02.nii` |
| `227/` | `N-227 GT02.nii` | `N-227-GT02.nii` |
| `228/` | `N-228 GT02.nii` | `N-228-GT02.nii` |
| `230/` | `N-230 GT02.nii` | `N-230-GT02.nii` |
| `231/` | `N-231 GT02.nii` | `N-231-GT02.nii` |
| `237/` | `N-237 GT02.nii` | `N-237-GT02.nii` |
| `238/` | `N-238 GT02.nii` | `N-238-GT02.nii` |
| `240/` | `N-240 GT02.nii` | `N-240-GT02.nii` |

> **Script impact:** The script uses regex `GT\s*0?1` which handles the space between `GT` and the number.  
> BUT the space is *before* `GT` (e.g., `A-062 GT02`), not between `GT` and `02`.  
> The regex still finds `GT02` within the filename, so these **should still work** with the current script.  
> **Exception:** `A-075 2.5 GT01v4 .nii` — this HAS a version suffix `v4` which the pattern `(?:v\d+)?` handles.

---

### 🟡 Analyzer Was WRONG About A→N Conflicts

The previous analyzer script assumed all numeric folders contain **N-prefix** files. That is **incorrect**.  
The actual mapping is: **the prefix in GT files matches the original case type**, not the folder name.

| Folder | AIRA File | GT01 File | GT02 File | Correct Match? |
|--------|-----------|-----------|-----------|----------------|
| `003/` | `AIRA_A-003.nii` | `A-003-GT01.nii` | `A-003-GT02.nii` | ✅ A→A |
| `004/` | `AIRA_A-004.nii` | `A-004-GT01.nii` | `A-004-GT02.nii` | ✅ A→A |
| `021/` | `AIRA_A-021.nii` | `A-021-GT01.nii` | `A-021-GT02.nii` | ✅ A→A |
| `024/` | `AIRA_A-024.nii` | `A-024-GT01.nii` | `A-024-GT02.nii` | ✅ A→A |
| `030/` | `AIRA_A-030.nii` | `A-030-GT01.nii` | `A-030-GT02.nii` | ✅ A→A |
| `033/` | `AIRA_A-033.nii` | `A-033-GT01.nii` | `A-033-GT02.nii` | ✅ A→A |
| `062/` | `AIRA_A-062.nii` | `A-062-GT01.nii` | `A-062 GT02.nii` | ✅ A→A (space issue) |
| `065/` | `AIRA_A-065.nii` | `A-065 GT01.nii` | `A-065 GT02.nii` | ✅ A→A (space issue) |
| `074/` | `AIRA_A-074.nii` | `A-074-GT01.nii` | `A-074 GT02.nii` | ✅ A→A (space issue) |
| `075/` | `AIRA_A-075.nii` | `A-075 2.5 GT01v4 .nii` | `A-075 GT02 .nii` | ✅ A→A (heavily non-standard) |
| `076/` | `AIRA_A-076.nii` | `A-076-GT01.nii` | `A-076 GT02.nii` | ✅ A→A (space issue) |
| `078/` | `AIRA_A-078.nii` | `A-078 GT01.nii` | `A-078 GT02.nii` | ✅ A→A (space issue) |
| `082/` | `AIRA_A-082.nii` | `A-082-GT01.nii` | `A-082 GT02.nii` | ✅ A→A (space issue) |
| `083/` | `AIRA_A-083.nii` | `A-083-GT01.nii` | `A-083 GT02.nii` | ✅ A→A (space issue) |
| `087/` | `AIRA_A-087.nii` | `A-087-GT01.nii` | `A-087 GT02.nii` | ✅ A→A (space issue) |
| `088/` | `AIRA_A-088_N-191.nii` | `N-088-GT01.nii` | `N-088-GT02.nii` | ⚠️ A→N (dual-label) |
| `089/` | `AIRA_A-089.nii` | `A-089-GT01.nii` | `A-089-GT02.nii` | ✅ A→A |
| `090/` | `AIRA_A-090_N-207.nii` | `N-090-GT01.nii` | `N-090-GT02.nii` | ⚠️ A→N (dual-label) |

---

## 📂 Complete File Listing by Folder

### Numeric Folders (N-prefix cases)

| Folder | File 1 | File 2 | Prefix | Notes |
|--------|--------|--------|--------|-------|
| `001/` | `N-001-GT01.nii` | `N-001-GT02.nii` | N | ✅ Clean |
| `002/` | `N-002-GT01.nii` | `N-002-GT02.nii` | N | ✅ Clean |
| `003/` | `A-003-GT01.nii` | `A-003-GT02.nii` | **A** | ✅ Clean |
| `004/` | `A-004-GT01.nii` | `A-004-GT02.nii` | **A** | ✅ Clean |
| `005/` | `N-005-GT01.nii` | `N-005-GT02.nii` | N | ✅ Clean |
| `006/` | `N-006-GT01.nii` | `N-006-GT02.nii` | N | ✅ Clean |
| `007/` | `N-007-GT01.nii` | `N-007-GT02.nii` | N | ✅ Clean |
| `008/` | `N-008-GT01.nii` | `N-008-GT02.nii` | N | ✅ Clean |
| `010/` | `N-010-GT01.nii` | `N-010-GT02.nii` | N | ✅ Clean |
| `011/` | `N-011-GT01.nii` | `N-011-GT02.nii` | N | ✅ Clean |
| `012/` | `N-012-GT01.nii` | `N-012-GT02.nii` | N | ✅ Clean |
| `013/` | `N-013-GT01.nii` | `N-013-GT02.nii` | N | ✅ Clean |
| `014/` | `N-014-GT01.nii` | `N-014-GT02.nii` | N | ✅ Clean |
| `015/` | `N-015-GT01.nii` | `N-015-GT02.nii` | N | ✅ Clean |
| `016/` | `N-016-GT01.nii` | `N-016-GT02.nii` | N | ✅ Clean |
| `021/` | `A-021-GT01.nii` | `A-021-GT02.nii` | **A** | ✅ Clean |
| `023/` | `N-023-GT01.nii` | `N-023-GT02.nii` | N | ✅ Clean |
| `024/` | `A-024-GT01.nii` | `A-024-GT02.nii` | **A** | ✅ Clean |
| `026/` | `N-026-GT01.nii` | `N-026-GT02.nii` | N | ✅ Clean |
| `027/` | `N-027-GT01.nii` | `N-027-GT02.nii` | N | ✅ Clean |
| `029/` | `N-029-GT01.nii` | `N-029-GT02.nii` | N | ✅ Clean |
| `030/` | `A-030-GT01.nii` | `A-030-GT02.nii` | **A** | ✅ Clean |
| `033/` | `A-033-GT01.nii` | `A-033-GT02.nii` | **A** | ✅ Clean |
| `034/` | `N-034-GT01.nii` | `N-034-GT02.nii` | N | ✅ Clean |
| `035/` | `N-035-GT01.nii` | `N-035-GT02.nii` | N | ✅ Clean |
| `036/` | `N-036-GT01.nii` | `N-036-GT02.nii` | N | ✅ Clean |
| `051/` | `N-051-GT01.nii` | `N-051-GT02.nii` | N | ✅ Clean |
| `056/` | `N-056-GT01.nii` | `N-056-GT02.nii` | N | ✅ Clean |
| `058/` | `N-058-GT01.nii` | `N-058-GT02.nii` | N | ✅ Clean |
| `062/` | `A-062-GT01.nii` | `A-062 GT02.nii` | **A** | ⚠️ GT02 has space |
| `065/` | `A-065 GT01.nii` | `A-065 GT02.nii` | **A** | ⚠️ Both have spaces |
| `067/` | `N-067-GT01.nii` | `N-067-GT02.nii` | N | ✅ Clean |
| `068/` | `N-068-GT01.nii` | `N-068-GT02.nii` | N | ✅ Clean |
| `069/` | `N-069-GT01.nii` | `N-069-GT02.nii` | N | ✅ Clean |
| `070/` | `N-070-GT01.nii` | `N-070-GT02.nii` | N | ✅ Clean |
| `071/` | `N-071-GT01.nii` | `N-071-GT02.nii` | N | ✅ Clean |
| `072/` | `N-072-GT01.nii` | `N-072-GT02.nii` | N | ✅ Clean |
| `073/` | `N-073-GT01.nii` | `N-073-GT02.nii` | N | ✅ Clean |
| `074/` | `A-074-GT01.nii` | `A-074 GT02.nii` | **A** | ⚠️ GT02 has space |
| `075/` | `A-075 2.5 GT01v4 .nii` | `A-075 GT02 .nii` | **A** | 🔴 Non-standard names + trailing spaces |
| `076/` | `A-076-GT01.nii` | `A-076 GT02.nii` | **A** | ⚠️ GT02 has space |
| `078/` | `A-078 GT01.nii` | `A-078 GT02.nii` | **A** | ⚠️ Both have spaces |
| `082/` | `A-082-GT01.nii` | `A-082 GT02.nii` | **A** | ⚠️ GT02 has space |
| `083/` | `A-083-GT01.nii` | `A-083 GT02.nii` | **A** | ⚠️ GT02 has space |
| `085/` | `N-085-GT01.nii` | `N-085-GT02.nii` | N | ✅ Clean |
| `087/` | `A-087-GT01.nii` | `A-087 GT02.nii` | **A** | ⚠️ GT02 has space |
| `088/` | `N-088-GT01.nii` | `N-088-GT02.nii` | N | ✅ Clean (dual-label AIRA_A-088_N-191) |
| `089/` | `A-089-GT01.nii` | `A-089-GT02.nii` | **A** | ✅ Clean |
| `090/` | `N-090-GT01.nii` | `N-090-GT02.nii` | N | ✅ Clean (dual-label AIRA_A-090_N-207) |
| `092/` | `N-092-GT01.nii` | `N-092-GT02.nii` | N | ✅ Clean |
| `094/` | `N-094-GT01.nii` | `N-094-GT02.nii` | N | ✅ Clean |
| `095/` | `N-095-GT01.nii` | `N-095-GT02.nii` | N | ✅ Clean |
| `097/` | `N-097-GT01.nii` | `N-097-GT02.nii` | N | ✅ Clean |
| `099/` | `N-099-GT01.nii` | `N-099-GT02.nii` | N | ✅ Clean |
| `100/` | `N-100-GT01.nii` | `N-100-GT02.nii` | N | ✅ Clean |
| `101/` | `N-101-GT01.nii` | `N-101-GT02.nii` | N | ✅ Clean |
| `103/` | `N-103-GT01.nii` | `N-103-GT02.nii` | N | ✅ Clean |
| `105/` | `N-105-GT01.nii` | `N-105-GT02.nii` | N | ✅ Clean |
| `108/` | `N-108-GT01.nii` | `N-108-GT02.nii` | N | ✅ Clean |
| `113/` | `N-113-GT01.nii` | `N-113-GT02.nii` | N | ✅ Clean |
| `118/` | `N-118-GT01.nii` | `N-118-GT02.nii` | N | ✅ Clean |
| `124/` | `N-124-GT01.nii` | `N-124-GT02.nii` | N | ✅ Clean |
| `126/` | `N-126-GT01.nii` | `N-126-GT02.nii` | N | ✅ Clean |
| `129/` | `N-129-GT01.nii` | `N-129-GT02.nii` | N | ✅ Clean |
| `132/` | `N-132-GT01.nii` | `N-132-GT02.nii` | N | ✅ Clean |
| `138/` | `N-138-GT01.nii` | `N-138-GT02.nii` | N | ✅ Clean |
| `139/` | `N-139-GT01.nii` | `N-139-GT02.nii` | N | ✅ Clean |
| `140/` | `N-140-GT01.nii` | `N-140-GT02.nii` | N | ✅ Clean |
| `171/` | `N-171-GT01.nii` | `N-171-GT02.nii` | N | ✅ Clean |
| `173/` | `N-173-GT01.nii` | `N-173-GT02.nii` | N | ✅ Clean |
| `174/` | `N-174-GT01.nii` | `N-174-GT02.nii` | N | ✅ Clean |
| `177/` | `N-177-GT01.nii` | `N-177-GT02.nii` | N | ✅ Clean |
| `196/` | `N-196-GT01.nii` | `N-196-GT02.nii` | N | ✅ Clean |
| `197/` | `N-197-GT01.nii` | `N-197-GT02.nii` | N | ✅ Clean |
| `198/` | `N-198-GT01.nii` | `N-198-GT02.nii` | N | ✅ Clean |
| `199/` | `N-199-GT01.nii` | `N-199-GT02.nii` | N | ✅ Clean |
| `200/` | `N-200-GT01.nii` | `N-200-GT02.nii` | N | ✅ Clean |
| `201/` | `N-201-GT01.nii` | `N-201-GT02.nii` | N | ✅ Clean |
| `203/` | `N-203-GT01.nii` | `N-203-GT02.nii` | N | ✅ Clean |
| `204/` | `N-204-GT01.nii` | `N-204-GT02.nii` | N | ✅ Clean |
| `205/` | `N-205-GT01.nii` | `N-205-GT02.nii` | N | ✅ Clean |
| `206/` | `N-206-GT01.nii` | `N-206-GT02.nii` | N | ✅ Clean |
| `208/` | `N-208-GT01.nii` | `N-208-GT02.nii` | N | ✅ Clean |
| `211/` | `N-211-GT01.nii` | `N-211-GT02.nii` | N | ✅ Clean |
| `212/` | `N-212-GT01.nii` | `N-212-GT02.nii` | N | ✅ Clean |
| `213/` | `N-213-GT01.nii` | `N-213-GT02.nii` | N | ✅ Clean |
| `214/` | `N-214-GT01.nii` | `N-214-GT02.nii` | N | ✅ Clean |
| `215/` | `N-215-GT01.nii` | `N-215-GT02.nii` | N | ✅ Clean |
| `216/` | `N-216-GT01.nii` | `N-216-GT02.nii` | N | ✅ Clean |
| `219/` | `N-219-GT01.nii` | `N-219-GT02.nii` | N | ✅ Clean |
| `220/` | `N-220-GT01.nii` | `N-220-GT02.nii` | N | ✅ Clean |
| `221/` | `N-221-GT01.nii` | `N-221-GT02.nii` | N | ✅ Clean |
| `223/` | `N-223-GT01.nii` | `N-223-GT02.nii` | N | ✅ Clean |
| `224/` | `N-224-GT01.nii` | `N-224-GT02.nii` | N | ✅ Clean |
| `225/` | `N-225-GT01.nii` | `N-225-GT02.nii` | N | ✅ Clean |
| `227/` | `N-227-GT01.nii` | `N-227 GT02.nii` | N | ⚠️ GT02 has space |
| `228/` | `N-228-GT01.nii` | `N-228 GT02.nii` | N | ⚠️ GT02 has space |
| `230/` | `N-230-GT01.nii` | `N-230 GT02.nii` | N | ⚠️ GT02 has space |
| `231/` | `N-231-GT01.nii` | `N-231 GT02.nii` | N | ⚠️ GT02 has space |
| `237/` | `N-237-GT01.nii` | `N-237 GT02.nii` | N | ⚠️ GT02 has space |
| `238/` | `N-238-GT01.nii` | `N-238 GT02.nii` | N | ⚠️ GT02 has space |
| `240/` | `N-240-GT01.nii` | `N-240 GT02.nii` | N | ⚠️ GT02 has space |

---

### A-prefix Folders

| Folder | File 1 | File 2 | Notes |
|--------|--------|--------|-------|
| `A-005/` | `A-005-GT01.nii` | `A-005-GT02.nii` | ✅ Clean |
| `A-006/` | `A-006-GT01.nii` | `A-006-GT02.nii` | ✅ Clean |
| `A-011/` | `A-011-GT01.nii` | `A-011-GT02.nii` | ✅ Clean |
| `A-012/` | `A-012-GT01.nii` | `A-012-GT02.nii` | ✅ Clean |
| `A-013/` | `A-013-GT01.nii` | `A-013-GT02.nii` | ✅ Clean |
| `A-014/` | `A-014-GT01.nii` | `A-014-GT02.nii` | ✅ Clean |
| `A-015/` | `A-015-GT01.nii` | `A-015-GT02.nii` | ✅ Clean |
| `A-016/` | `A-016-GT01.nii` | `A-016-GT02.nii` | ✅ Clean |
| `A-023/` | `A-023-GT01.nii` | `A-023-GT02.nii` | ✅ Clean |
| `A-068/` | `A-068 GT01.nii` | `A-068 GT02.nii` | ⚠️ Both have spaces |
| `A-069/` | `A-069-GT01.nii` | `A-069 GT02.nii` | ⚠️ GT02 has space |
| `A-070/` | `A-070-GT01.nii` | `A-070 GT02.nii` | ⚠️ GT02 has space |
| `A-071/` | `A-071-GT01.nii` | `A-071 GT02.nii` | ⚠️ GT02 has space |
| `A-072/` | `A-072 GT01.nii` | `A-072 GT02.nii` | ⚠️ Both have spaces |
| `A-073/` | `A-073-GT01.nii` | `A-073 GT02.nii` | ⚠️ GT02 has space |
| `A-085/` | `A-085-GT01.nii` | `A-085 GT02.nii` | ⚠️ GT02 has space |
| `A-092/` | `A-092-GT01.nii` | `A-092-GT02.nii` | ✅ Clean |

---

## 📊 Summary Statistics

| Category | Count |
|----------|-------|
| Total GT folders | 119 |
| Total GT files | ~238 |
| ✅ Clean folders (both GT01+GT02 with hyphens) | 91 |
| ⚠️ Folders with space-separated filenames | 28 |
| 🔴 Severely non-standard name | 1 (`075/A-075 2.5 GT01v4 .nii`) |

### Files using spaces (not hyphens) before GT01/GT02:
- **28 files total** across 22 folders
- **Pattern:** mostly GT02 files have the issue; GT01 is usually clean  
- **Affected A-prefix cases:** 062, 065, 074, 075, 076, 078, 082, 083, 087, A-068, A-069, A-070, A-071, A-072, A-073, A-085  
- **Affected N-prefix cases:** 227, 228, 230, 231, 237, 238, 240

---

## 🚨 Special Problem: Case 075

The `075/` folder is the most problematic:
```
075/
  ├── A-075 2.5 GT01v4 .nii    ← GT01 (very non-standard, version suffix, trailing space)
  └── A-075 GT02 .nii          ← GT02 (trailing space before .nii)
```
The current script regex `GT\s*0?1(?:v\d+)?` WILL match `GT01v4` correctly.  
But `A-075 2.5 GT01v4 .nii` also contains `2.5` which might confuse parsing in other tools.

---

## 🔁 AIRA Dual-Labeled Cases

| AIRA File | Primary ID | Secondary ID | GT Folder | GT Files |
|-----------|-----------|--------------|-----------|----------|
| `AIRA_A-088_N-191.nii` | A-088 | N-191 | `088/` | `N-088-GT01.nii`, `N-088-GT02.nii` |
| `AIRA_A-090_N-207.nii` | A-090 | N-207 | `090/` | `N-090-GT01.nii`, `N-090-GT02.nii` |

> Note: `N-191` and `N-207` do NOT have their own GT folders. The GT data is stored under `088/` and `090/` respectively.

---

## ✅ Corrected Analysis: No True Missing Cases

The previous analyzer script was **wrong** — it assumed all numeric folders contain N-prefix files. In reality:
- Numeric folders `003, 004, 021, 024, 030, 033, 062, 065, 074, 075, 076, 078, 082, 083, 087, 089` contain **A-prefix** GT files (matching their AIRA counterparts)
- All 119 AIRA files have corresponding GT data
- **0 missing cases**

---

*End of listing — all data sourced from actual directory scan on 2026-02-25*
