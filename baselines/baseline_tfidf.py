#!/usr/bin/env python3
"""Reference baseline: character n-gram TF-IDF + logistic regression.

This is the number to beat on the official test split, and it is deliberately
naive. A high score here is NOT proof of a good detector: part of your job is
to find out *why* it scores what it scores.

    python baselines/baseline_tfidf.py            # trains, evaluates, saves models/baseline_tfidf.joblib
"""
import sys, json, time
from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, roc_auc_score, f1_score, confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from psdetect.data import load_dataset  # noqa: E402

MAX_CHARS = 20_000  # truncate very long scripts to keep the baseline fast

def main():
    df = load_dataset()
    df["text"] = df.text.str[:MAX_CHARS]
    tr, va, te = (df[df.split == s] for s in ("train", "val", "test"))
    model = make_pipeline(
        TfidfVectorizer(analyzer="char", ngram_range=(3, 5), max_features=200_000, sublinear_tf=True, min_df=2),
        LogisticRegression(max_iter=2000, C=4.0),
    )
    t0 = time.time(); model.fit(tr.text, tr.label); fit_s = time.time() - t0
    out = {}
    for name, part in (("val", va), ("test", te)):
        p = model.predict_proba(part.text)[:, 1]; yhat = (p >= 0.5).astype(int)
        out[name] = {"roc_auc": round(roc_auc_score(part.label, p), 4),
                     "f1": round(f1_score(part.label, yhat), 4),
                     "confusion[[tn,fp],[fn,tp]]": confusion_matrix(part.label, yhat).tolist()}
        print(f"== {name}\n" + classification_report(part.label, yhat, target_names=["benign", "malicious"], digits=4))
    out["fit_seconds"] = round(fit_s, 1)
    print(json.dumps(out, indent=2))
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump(model, ROOT / "models" / "baseline_tfidf.joblib")
    (ROOT / "baselines" / "baseline_results.json").write_text(json.dumps(out, indent=2) + "\n")

if __name__ == "__main__":
    main()
