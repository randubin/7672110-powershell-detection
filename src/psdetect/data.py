"""Load the raw dataset into a DataFrame and apply the official frozen split.

    from psdetect.data import load_dataset
    df = load_dataset()            # all samples, with split column
    train = df[df.split == "train"]
"""
from __future__ import annotations
import hashlib
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
SPLIT = ROOT / "data" / "splits" / "split_v1.csv"

def read_raw(raw_dir: Path = RAW) -> pd.DataFrame:
    rows = []
    for label_name, label in (("benign", 0), ("malicious", 1)):
        d = raw_dir / label_name
        if not d.is_dir():
            raise FileNotFoundError(f"{d} missing - run: python scripts/download_data.py")
        for p in sorted(d.glob("*.ps1")):
            b = p.read_bytes()
            rows.append({
                "sha256": hashlib.sha256(b).hexdigest(),
                "file": f"{label_name}/{p.name}",
                "label": label,
                "n_bytes": len(b),
                "text": b.decode("utf-8-sig", errors="replace"),
            })
    return pd.DataFrame(rows)

def load_dataset(raw_dir: Path = RAW, split_file: Path = SPLIT, drop_excluded: bool = True) -> pd.DataFrame:
    df = read_raw(raw_dir)
    sp = pd.read_csv(split_file)
    df = df.merge(sp[["file", "split"]], on="file", how="left")
    if drop_excluded:
        df = df[df.split.isin(["train", "val", "test"])].reset_index(drop=True)
    return df
