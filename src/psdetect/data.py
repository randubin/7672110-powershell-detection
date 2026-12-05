"""Load the dataset into a pandas DataFrame with the official frozen split.

    from psdetect.data import load_dataset
    df = load_dataset()                 # train + val + test, column `split`
    train = df[df.split == "train"]

Two sources, picked automatically:
  1. "lfs" (default): data/splits/{train,val,test}.zip, stored in this repo with Git LFS.
     Password-protected (password: infected) so antivirus does not quarantine the clone
     and nobody runs a script by accident. Files are read in memory, never extracted to disk.
  2. "raw": data/raw/{benign,malicious}/ from scripts/download_data.py (upstream copy).

WARNING: the malicious samples are real malware. Work inside a virtual machine and never execute them.
"""
from __future__ import annotations
import hashlib
import zipfile
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
SPLITS_DIR = ROOT / "data" / "splits"
SPLIT = SPLITS_DIR / "split_v1.csv"
ZIP_PASSWORD = b"infected"
SPLITS = ("train", "val", "test")
LABELS = {"benign": 0, "malicious": 1}


def _row(file: str, b: bytes) -> dict:
    return {
        "sha256": hashlib.sha256(b).hexdigest(),
        "file": file,                                   # e.g. "malicious/d_Mal_12.ps1"
        "label": LABELS[file.split("/")[0]],
        "n_bytes": len(b),
        "text": b.decode("utf-8-sig", errors="replace"),
    }


def _is_lfs_pointer(p: Path) -> bool:
    return p.stat().st_size < 1024 and p.read_bytes().startswith(b"version https://git-lfs")


def read_lfs(splits=SPLITS, splits_dir: Path = SPLITS_DIR) -> pd.DataFrame:
    rows = []
    for s in splits:
        p = splits_dir / f"{s}.zip"
        if not p.exists():
            raise FileNotFoundError(f"{p} missing")
        if _is_lfs_pointer(p):
            raise RuntimeError(
                f"{p.name} is a Git LFS pointer, not data. Run:  git lfs install && git lfs pull\n"
                "or use the upstream copy:  python scripts/download_data.py  and load_dataset(source='raw')")
        with zipfile.ZipFile(p) as z:
            for info in z.infolist():
                if info.is_dir() or not info.filename.endswith(".ps1"):
                    continue
                rel = info.filename.split("/", 1)[1]    # strip "<split>/"
                r = _row(rel, z.read(info, pwd=ZIP_PASSWORD))
                r["split"] = s
                rows.append(r)
    return pd.DataFrame(rows)


def read_raw(raw_dir: Path = RAW) -> pd.DataFrame:
    rows = []
    for name in LABELS:
        d = raw_dir / name
        if not d.is_dir():
            raise FileNotFoundError(f"{d} missing - run: python scripts/download_data.py")
        rows += [_row(f"{name}/{p.name}", p.read_bytes()) for p in sorted(d.glob("*.ps1"))]
    return pd.DataFrame(rows)


def load_dataset(source: str = "auto", splits=SPLITS) -> pd.DataFrame:
    """source: "auto" (LFS zips if present, else raw), "lfs" or "raw"."""
    if source == "auto":
        zips = [SPLITS_DIR / f"{s}.zip" for s in splits]
        if all(z.exists() and not _is_lfs_pointer(z) for z in zips):
            source = "lfs"
        elif (RAW / "benign").is_dir():
            source = "raw"
        else:
            source = "lfs"  # read_lfs raises a clear "run git lfs pull" message
    if source == "lfs":
        return read_lfs(splits).sort_values("file").reset_index(drop=True)
    df = read_raw().merge(pd.read_csv(SPLIT)[["file", "split"]], on="file", how="left")
    return df[df.split.isin(splits)].sort_values("file").reset_index(drop=True)
