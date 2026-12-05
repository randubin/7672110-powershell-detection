#!/usr/bin/env python3
"""Sanity-check the raw dataset: counts, empties, exact/near duplicates, cross-class overlap.

Run after download_data.py. Exits non-zero if the data does not match what the split expects.
"""
import hashlib, re, sys, collections
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from psdetect.data import read_raw, SPLIT  # noqa: E402

def norm_hash(t: str) -> str:
    return hashlib.sha256(re.sub(r"\s+", " ", t.lower()).strip().encode()).hexdigest()

def main() -> int:
    df = read_raw()
    df["norm"] = df.text.map(norm_hash)
    print("samples per class:", df.label.map({0: "benign", 1: "malicious"}).value_counts().to_dict())
    print("empty files:", int((df.n_bytes == 0).sum()))
    print("exact duplicate files:", int(df.duplicated("sha256").sum()))
    print("whitespace/case duplicates:", int(df.duplicated("norm").sum()))
    cross = set(df[df.label == 0].norm) & set(df[df.label == 1].norm)
    print("same script in both classes:", len(cross))
    sp = pd.read_csv(SPLIT)
    m = df.merge(sp, on="file", how="outer", indicator=True, suffixes=("", "_split"))
    missing = m[m._merge != "both"]
    bad_hash = m[(m._merge == "both") & (m.sha256 != m.sha256_split)]
    print("split file:", sp.split.value_counts().to_dict())
    if len(missing) or len(bad_hash):
        print(f"[!!] {len(missing)} files not matched, {len(bad_hash)} hash mismatches vs split_v1.csv")
        return 1
    print("[ok] dataset matches split_v1.csv")
    return 0

if __name__ == "__main__":
    sys.exit(main())
