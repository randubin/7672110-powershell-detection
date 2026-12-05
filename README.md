# 7672110 — Final Project: Robust Detection of Malicious PowerShell

פרויקט מסכם בקורס 7672110 (50% מהציון). ההנחיות המלאות: [docs/assignment.docx](docs/assignment.docx).

**הגשה:** 31.12.2026 בשעה 23:00 · **הצגות:** 3.1.2027

> ⚠️ **אזהרת בטיחות:** תיקיית `malicious` מכילה נוזקות אמיתיות. מתייחסים לכל קובץ כטקסט בלבד.
> לעולם לא מריצים אף סקריפט מה-dataset. מומלץ לעבוד בתוך VM או sandbox. סביר שהאנטי-וירוס יסמן את הקבצים;
> הוסיפו החרגה לתיקייה `data/raw` בלבד.

## Quick start

```bash
git clone https://github.com/randubin/7672110-powershell-detection.git
cd 7672110-powershell-detection
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_data.py      # ~52 MB, verifies SHA-256, extracts to data/raw/
python scripts/check_dataset.py      # sanity check against the official split
python baselines/baseline_tfidf.py   # reference baseline (~1-2 min on a laptop)
```

> Why a download script? The upstream repo stores the zips with **Git LFS**. A plain `git clone`
> or the GitHub "Download ZIP" button gives 130-byte pointer files instead of data.
> The script fetches the real files, pinned to upstream commit `9489a9d`.

## What's here

| Path | Content |
|---|---|
| `docs/assignment.docx` | The assignment (Hebrew): requirements, deliverables, grading |
| `scripts/download_data.py` | Downloads and verifies the raw dataset |
| `scripts/check_dataset.py` | Counts, empty files, duplicates, overlap, split consistency |
| `src/psdetect/data.py` | `load_dataset()` → pandas DataFrame with the official split |
| `data/splits/split_v1.csv` | **Official frozen split**: 70/15/15, stratified; 1 empty file and 7 duplicates excluded |
| `baselines/baseline_tfidf.py` | Char n-gram TF-IDF + logistic regression baseline |
| `baselines/baseline_results.json` | Baseline scores (the reference numbers in the assignment) |
| `templates/predict_template.py` | **Required** inference interface for your submission |
| `templates/SUBMISSION_README_TEMPLATE.md` | README skeleton for your own repo |

## Dataset

| | Files | Notes |
|---|---|---|
| benign | 2,307 | 1 empty file, 5 exact duplicates |
| malicious | 2,260 | — |
| after cleaning | 4,559 | train 3,191 · val 684 · test 684 |

Baseline on the official test split: **F1 = 0.986, ROC-AUC = 0.999**.
Don't trust this number before you understand it. Explaining *why* it is so high is part of the assignment.

## Credit

The dataset is by **Manish Kumar Meher**, *PowerShell Malware Dataset* (2025),
<https://github.com/mkmeher/powershell-malware-dataset>, MIT License, DOI
[10.5281/zenodo.19634644](https://doi.org/10.5281/zenodo.19634644).
It is not redistributed here. Cite it in your report and in your repository:

```bibtex
@misc{meher2025powershell,
  author = {Meher, Manish Kumar},
  title  = {PowerShell Malware Dataset},
  year   = {2025},
  doi    = {10.5281/zenodo.19634644},
  url    = {https://github.com/mkmeher/powershell-malware-dataset}
}
```

Course code in this repo: MIT License.
