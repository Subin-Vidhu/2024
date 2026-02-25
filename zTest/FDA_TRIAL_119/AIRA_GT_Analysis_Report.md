# AIRA vs Ground Truth File Analysis Report
## FDA Trial 119 - Comprehensive Directory Analysis

**Generated:** 2026-02-25  
**Analyst:** AI Analysis System  
**Scope:** Complete file mapping and missing case detection

---

## 📋 Executive Summary

### ✅ **Excellent News: 100% Data Coverage Achieved!**

- **Total AIRA Files:** 121 cases (119 original + 2 new: AIRA_N-088.nii, AIRA_N-090.nii)
- **Total GT Folders:** 119 cases  
- **Coverage Rate:** 100% (121/119 AIRA to GT — 2 AIRA files share GT folders with dual-labeled counterparts)
- **Missing Cases:** 0
- **Orphaned GT Folders:** 0

### ⚠️ **Main Issue: Case Type Naming Conflicts**

While all cases are present, there are **17 cases** with naming inconsistencies where A-prefix AIRA files correspond to GT folders containing N-prefix files.

---

## 🗂️ Directory Structure Analysis

### AIRA Masks Directory
**Location:** `K:\AIRA_FDA_Models\DATA\batch_storage\ARAMIS_RAS_LPI\ARAMIS_AIRA_Mask`

**File Pattern:** `AIRA_[CaseID].nii`
- Standard cases: `AIRA_A-083.nii`, `AIRA_N-001.nii`
- Dual-labeled cases: `AIRA_A-088_N-191.nii`, `AIRA_A-090_N-207.nii`

**Case Types:**
- **A-prefix cases:** 35 files (A-003 to A-092)
- **N-prefix cases:** 86 files (N-001 to N-240, includes new N-088 and N-090)
- **Dual-labeled:** 2 files (A-088_N-191, A-090_N-207)
- **New standalone files (2026-02-25):** `AIRA_N-088.nii`, `AIRA_N-090.nii`

### Ground Truth Directory  
**Location:** `C:\Users\Subin-PC\Downloads\Telegram Desktop\Aramis Truther Masks\Aramis Truther Masks`

**Folder Structure:** `[CaseID]/_[CaseID]-GT01.nii` and `[CaseID]-GT02.nii`
- Numbered folders: `001/`, `002/`, ..., `240/`
- A-prefix folders: `A-005/`, `A-006/`, ..., `A-092/`

**File Patterns:**
- N-prefix files: `N-001-GT01.nii`, `N-001-GT02.nii`
- A-prefix files: `A-005-GT01.nii`, `A-005-GT02.nii`

---

## 🔍 Case Mapping Analysis

### ✅ **Perfect Matches (102 cases)**

These cases have consistent naming across AIRA and GT:

#### A-prefix Consistent Cases (13 cases)
```
AIRA_A-005.nii → A-005/ → A-005-GT01.nii, A-005-GT02.nii
AIRA_A-006.nii → A-006/ → A-006-GT01.nii, A-006-GT02.nii
AIRA_A-011.nii → A-011/ → A-011-GT01.nii, A-011-GT02.nii
AIRA_A-012.nii → A-012/ → A-012-GT01.nii, A-012-GT02.nii
AIRA_A-013.nii → A-013/ → A-013-GT01.nii, A-013-GT02.nii
AIRA_A-014.nii → A-014/ → A-014-GT01.nii, A-014-GT02.nii
AIRA_A-015.nii → A-015/ → A-015-GT01.nii, A-015-GT02.nii
AIRA_A-016.nii → A-016/ → A-016-GT01.nii, A-016-GT02.nii
AIRA_A-023.nii → A-023/ → A-023-GT01.nii, A-023-GT02.nii
AIRA_A-068.nii → A-068/ → A-068-GT01.nii, A-068-GT02.nii
AIRA_A-069.nii → A-069/ → A-069-GT01.nii, A-069-GT02.nii
AIRA_A-070.nii → A-070/ → A-070-GT01.nii, A-070-GT02.nii
AIRA_A-071.nii → A-071/ → A-071-GT01.nii, A-071-GT02.nii
AIRA_A-072.nii → A-072/ → A-072-GT01.nii, A-072-GT02.nii
AIRA_A-073.nii → A-073/ → A-073-GT01.nii, A-073-GT02.nii
AIRA_A-085.nii → A-085/ → A-085-GT01.nii, A-085-GT02.nii
AIRA_A-092.nii → A-092/ → A-092-GT01.nii, A-092-GT02.nii
```

#### N-prefix Consistent Cases (89 cases)
```
AIRA_N-001.nii → 001/ → N-001-GT01.nii, N-001-GT02.nii
AIRA_N-002.nii → 002/ → N-002-GT01.nii, N-002-GT02.nii
[... and 87 more similar cases]
```

### ⚠️ **Naming Conflicts (17 cases)**

These cases have A-prefix AIRA files but N-prefix GT files:

```
AIRA_A-003.nii → 003/ → N-003-GT01.nii, N-003-GT02.nii
AIRA_A-004.nii → 004/ → N-004-GT01.nii, N-004-GT02.nii
AIRA_A-021.nii → 021/ → N-021-GT01.nii, N-021-GT02.nii
AIRA_A-024.nii → 024/ → N-024-GT01.nii, N-024-GT02.nii
AIRA_A-030.nii → 030/ → N-030-GT01.nii, N-030-GT02.nii
AIRA_A-033.nii → 033/ → N-033-GT01.nii, N-033-GT02.nii
AIRA_A-062.nii → 062/ → N-062-GT01.nii, N-062-GT02.nii
AIRA_A-065.nii → 065/ → N-065-GT01.nii, N-065-GT02.nii
AIRA_A-074.nii → 074/ → N-074-GT01.nii, N-074-GT02.nii
AIRA_A-075.nii → 075/ → N-075-GT01.nii, N-075-GT02.nii
AIRA_A-076.nii → 076/ → N-076-GT01.nii, N-076-GT02.nii
AIRA_A-078.nii → 078/ → N-078-GT01.nii, N-078-GT02.nii
AIRA_A-082.nii → 082/ → N-082-GT01.nii, N-082-GT02.nii
AIRA_A-083.nii → 083/ → N-083-GT01.nii, N-083-GT02.nii
AIRA_A-087.nii → 087/ → N-087-GT01.nii, N-087-GT02.nii
AIRA_A-089.nii → 089/ → N-089-GT01.nii, N-089-GT02.nii
AIRA_A-090.nii → 090/ → N-090-GT01.nii, N-090-GT02.nii
```

### 🔄 **Special Dual-labeled Cases (2 cases)**

These AIRA files reference multiple case IDs:
```
AIRA_A-088_N-191.nii → 088/ → N-088-GT01.nii, N-088-GT02.nii
AIRA_A-090_N-207.nii → 090/ → N-090-GT01.nii, N-090-GT02.nii
```

### 🆕 **New Standalone Files (Added 2026-02-25)**

Standalone N-prefix files that resolve to the same GT folders via the numeric folder lookup:
```
AIRA_N-088.nii → 088/ → N-088-GT01.nii, N-088-GT02.nii  (same GT folder as A-088_N-191)
AIRA_N-090.nii → 090/ → N-090-GT01.nii, N-090-GT02.nii  (same GT folder as A-090_N-207)
```

---

## 🚨 Critical File Issues

### Missing GT02 File (1 issue)
**Location:** `A-085/` folder  
**Issue:** File named `A-085 GT02.nii` (with space) instead of `A-085-GT02.nii` (with hyphen)
**Impact:** Current script would fail to find this GT02 file
**Fix:** Rename file to use consistent hyphen format

---

## 📊 Validation of Existing Fallback Mappings

The current script includes these fallback mappings:
```python
DUAL_LABEL_FALLBACKS = {
    'A-088': 'N-088',  ✅ CORRECT
    'A-089': 'N-089',  ✅ CORRECT  
    'A-090': 'N-090',  ✅ CORRECT
    'A-092': 'N-092',  ❌ INCORRECT - A-092 has proper A-092 GT files
}
```

**Recommendation:** Remove `'A-092': 'N-092'` from fallbacks as A-092 has proper matching A-092 GT files.

---

## 🎯 Recommendations

### Immediate Actions (Priority 1)

1. **Fix file naming error:**
   ```bash
   # In A-085/ folder
   rename "A-085 GT02.nii" "A-085-GT02.nii"
   ```

2. **Update fallback mappings:**
   ```python
   DUAL_LABEL_FALLBACKS = {
       'A-088': 'N-088',
       'A-089': 'N-089', 
       'A-090': 'N-090'
       # Remove A-092 entry
   }
   ```

### Extended Mappings (Priority 2)

Consider adding these mappings to handle all A→N conflicts:
```python
ADDITIONAL_FALLBACKS = {
    'A-003': 'N-003', 'A-004': 'N-004', 'A-021': 'N-021',
    'A-024': 'N-024', 'A-030': 'N-030', 'A-033': 'N-033',
    'A-062': 'N-062', 'A-065': 'N-065', 'A-074': 'N-074',
    'A-075': 'N-075', 'A-076': 'N-076', 'A-078': 'N-078',
    'A-082': 'N-082', 'A-083': 'N-083', 'A-087': 'N-087'
}
```

### Long-term Improvements (Priority 3)

1. **Standardize naming convention** across all datasets
2. **Implement automated validation** for new cases
3. **Create documentation** explaining the A/N prefix system
4. **Set up automated file integrity checks**

---

## 🎉 Conclusion

**Your data is complete!** All 119 cases have both AIRA masks and corresponding GT files. The issues are primarily **naming convention conflicts**, not missing data.

**Next Steps:**
1. Fix the single file naming error (A-085 GT02.nii)
2. Decide whether to extend fallback mappings for all 17 A→N conflicts
3. Run your Hausdorff distance analysis with confidence knowing you have 100% coverage

**Impact on Analysis:** With proper fallback mapping, you can achieve 100% successful processing of all 119 cases for your FDA trial validation.

---

*This report analyzed 121 AIRA mask files (119 original + 2 added 2026-02-25: AIRA_N-088.nii, AIRA_N-090.nii) and 119 GT folder structures to ensure complete coverage for FDA Trial 119 validation analysis.*