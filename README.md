# 7672110 — Final Project: Robust Detection of Malicious PowerShell

פרויקט מסכם בקורס 7672110 (50% מהציון). ההנחיות המלאות: [docs/assignment.pdf](docs/assignment.pdf) (גרסת Word: [docs/assignment.docx](docs/assignment.docx)).

**הגשה:** 31.12.2026 בשעה 23:00 · **הצגות:** 3.1.2027

> [!CAUTION]
> **מערך הנתונים מכיל סקריפטים זדוניים אמיתיים.** כל העבודה (clone, ניתוח ואימון) מתבצעת בזהירות
> **ובתוך מכונה וירטואלית (VM) בלבד**, לא על מחשב אישי, מחשב עבודה או רשת ארגונית.
> לעולם לא מריצים אף סקריפט מה-dataset; כל הניתוח הוא ניתוח סטטי של טקסט.
> צלמו snapshot לפני שמתחילים, ונתקו תיקיות משותפות ו-clipboard משותף.
>
> **This dataset contains real malicious PowerShell scripts.** Do all work inside an isolated virtual machine.
> Never execute any sample. The data archives are password-protected (password: `infected`) so antivirus
> does not quarantine them and nothing runs by accident; the loader reads them in memory without extracting.

## Quick start (inside the VM)

```bash
git lfs install                      # required BEFORE cloning: the data is stored with Git LFS
git clone https://github.com/randubin/7672110-powershell-detection.git
cd 7672110-powershell-detection
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/check_dataset.py      # verifies every sample against the official split
python baselines/baseline_tfidf.py   # reference baseline (~2 min on a laptop)
```

```python
import sys; sys.path.insert(0, "src")
from psdetect.data import load_dataset
df = load_dataset()                  # columns: file, label (1 = malicious), split, text, n_bytes, sha256
train, val, test = (df[df.split == s] for s in ("train", "val", "test"))
```

If you cloned without Git LFS, the zips are small pointer files: run `git lfs pull`.
Fallback: `python scripts/download_data.py` fetches the upstream copy (SHA-256-verified, pinned to commit `9489a9d`)
into `data/raw/`; then use `load_dataset(source="raw")`. Both sources give identical data.

## What's here

| Path | Content |
|---|---|
| `docs/assignment.pdf` | **The assignment** (Hebrew): requirements, deliverables, grading (also `.docx`) |
| `data/splits/{train,val,test}.zip` | **The data** (Git LFS, password `infected`): `<split>/{benign,malicious}/*.ps1` |
| `scripts/download_data.py` | Fallback: downloads and verifies the upstream raw dataset |
| `scripts/check_dataset.py` | Verifies every sample (file + SHA-256) against the official split |
| `src/psdetect/data.py` | `load_dataset()` → pandas DataFrame with the official split |
| `templates/report_ieee/` | **Report template**: IEEE conference paper (LaTeX, `IEEEtran`) for Overleaf, all required sections |
| `docs/references.bib` | Example bibliography (BibTeX): recommended papers + mandatory dataset citation |
| `data/splits/split_v1.csv` | Official split manifest: file, SHA-256, label, split (70/15/15, stratified; 1 empty file and 7 duplicates excluded) |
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
The train/val/test archives in this repo are a re-packaging of the upstream raw files (MIT allows redistribution with attribution); no sample was modified. Cite it in your report and in your repository (also in [docs/references.bib](docs/references.bib)):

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
