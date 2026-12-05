#!/usr/bin/env python3
"""Download the PowerShell malware dataset (raw scripts) and verify integrity.

Source (credit): Manish Kumar Meher, "PowerShell Malware Dataset" (2025),
https://github.com/mkmeher/powershell-malware-dataset  (MIT, DOI 10.5281/zenodo.19634644)

The raw zips are stored with Git LFS upstream, so a plain `git clone` or the
GitHub "Download ZIP" button gives 130-byte pointer files. This script pulls
the real files from the LFS media endpoint, pinned to a fixed upstream commit,
and checks their SHA-256 before extracting.

SAFETY: the `malicious` folder contains real malware. Treat every file as text.
Never run any of these scripts. Work in a VM / sandbox, and expect your
antivirus to flag or quarantine them (add an exclusion for data/raw only).
"""
import argparse, hashlib, sys, urllib.request, zipfile
from pathlib import Path

UPSTREAM_COMMIT = "9489a9d8f50022092d6483e6599a2dac001af7a6"
BASE = f"https://media.githubusercontent.com/media/mkmeher/powershell-malware-dataset/{UPSTREAM_COMMIT}/data/raw"
FILES = {
    "benign.zip":    ("d45cbf36df05ce2aa8ba92726a1676203a0d99d93f281434ad29c925cd427769", 5438941),
    "malicious.zip": ("4fed2d4c7159f33aa0c0d3c8cce6d70575a57b6ce9cc86dd1ae93ccc86e7221c", 46051946),
}

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "data" / "raw"))
    ap.add_argument("--no-extract", action="store_true")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for name, (digest, size) in FILES.items():
        dst = out / name
        if dst.exists() and sha256(dst) == digest:
            print(f"[ok] {name} already present"); continue
        print(f"[..] downloading {name} ({size/1e6:.1f} MB)")
        urllib.request.urlretrieve(f"{BASE}/{name}", dst)
        if dst.stat().st_size != size or sha256(dst) != digest:
            print(f"[!!] checksum mismatch for {name}", file=sys.stderr); return 1
        print(f"[ok] {name} verified")
    if not a.no_extract:
        for name in FILES:
            with zipfile.ZipFile(out / name) as z:
                for m in z.infolist():  # guard against path traversal
                    if m.filename.startswith("/") or ".." in Path(m.filename).parts:
                        raise RuntimeError(f"unsafe path in zip: {m.filename}")
                z.extractall(out)
            print(f"[ok] extracted {name} -> {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
