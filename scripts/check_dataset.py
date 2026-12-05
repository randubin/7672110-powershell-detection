#!/usr/bin/env python3
"""Verify the dataset you have matches the official split (file list + SHA-256 of every sample).

    python scripts/check_dataset.py              # auto: LFS zips in the repo, else data/raw
    python scripts/check_dataset.py --source raw

WARNING: real malware. Run inside a virtual machine. Nothing here executes the scripts.
"""
import argparse, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from psdetect.data import load_dataset, SPLIT  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="auto", choices=["auto", "lfs", "raw"])
    df = load_dataset(ap.parse_args().source)
    ref = pd.read_csv(SPLIT)
    ref = ref[ref.split.isin(["train", "val", "test"])]
    print("loaded:", pd.crosstab(df.split, df.label.map({0: "benign", 1: "malicious"})).to_dict())
    print("empty samples:", int((df.n_bytes == 0).sum()), "| duplicate samples:", int(df.duplicated("sha256").sum()))
    m = df.merge(ref, on="file", how="outer", suffixes=("", "_ref"), indicator=True)
    bad = m[(m._merge != "both") | (m.sha256 != m.sha256_ref) | (m.split != m.split_ref) | (m.label != m.label_ref)]
    if len(bad):
        print(f"[!!] {len(bad)} samples do not match split_v1.csv, e.g.:\n{bad[['file', '_merge']].head()}")
        return 1
    print(f"[ok] all {len(df)} samples match split_v1.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
