# ⚠️ WARNING: REAL MALWARE / אזהרה: נוזקות אמיתיות

These archives contain **real malicious PowerShell scripts**. Work with them carefully and **only inside an
isolated virtual machine**. Never execute any sample. Never upload samples anywhere (including your own repo).

הקבצים כאן מכילים **סקריפטי PowerShell זדוניים אמיתיים**. עובדים איתם בזהירות **ורק בתוך מכונה וירטואלית מבודדת**.
אין להריץ אף סקריפט, ואין להעלות דגימות לשום מקום.

| File | Samples | Benign | Malicious |
|---|---|---|---|
| `train.zip` | 3,191 | 1,609 | 1,582 |
| `val.zip` | 684 | 345 | 339 |
| `test.zip` | 684 | 345 | 339 |

- Stored with **Git LFS**. Run `git lfs install` before cloning, or `git lfs pull` afterwards.
- Password: **`infected`** (standard convention for sharing malware samples). Layout: `<split>/{benign,malicious}/*.ps1`.
- Read them with `psdetect.data.load_dataset()`, which works in memory and never extracts to disk.
- `split_v1.csv`: every file with its SHA-256, label and split. `scripts/check_dataset.py` verifies the archives against it.

## Source and license
Re-packaged, unmodified, from M. K. Meher, *PowerShell Malware Dataset* (2025),
https://github.com/mkmeher/powershell-malware-dataset (commit 9489a9d), DOI 10.5281/zenodo.19634644.
Licensed under MIT: see [LICENSE-DATASET](LICENSE-DATASET).
