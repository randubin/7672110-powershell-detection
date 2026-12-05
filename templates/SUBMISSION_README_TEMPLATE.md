# <Project name> — PowerShell malicious-script detection

Course 7672110 final project · Student: <name, ID>

## Results (official test split + your own robustness tests)
| Model | Clean test F1 | AUC | <shift test 1> | <shift test 2> | ... |
|---|---|---|---|---|---|
| Course baseline (TF-IDF + LR) | | | | | |
| Paper reproduction: <paper> | | | | | |
| **Ours** | | | | | |

## Reproduce
```bash
pip install -r requirements.txt
python scripts/download_data.py
python train.py          # -> models/model.joblib
python evaluate.py       # -> results/*.json, figures/
```

## Repository layout
- `predict.py` — required inference interface (see course template)
- `models/` — trained model files (use Git LFS if > 50 MB)
- `notebooks/` — data exploration
- `report/` — final LaTeX sources (IEEE format: `main.tex`, `references.bib`, `figures/`) + `report.pdf`; Overleaf read-only link: <link>
- `presentation/slides.pdf`

## Credits
Dataset: M. K. Meher, *PowerShell Malware Dataset* (2025),
https://github.com/mkmeher/powershell-malware-dataset, DOI 10.5281/zenodo.19634644.
Course starter code: https://github.com/randubin/7672110-powershell-detection
