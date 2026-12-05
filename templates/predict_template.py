"""Required inference entry point for your submission (copy to the root of your repo as predict.py).

The course staff will run your model on hidden test sets with exactly this interface:

    from predict import load_model, predict_proba
    model = load_model()                       # loads from your repo's models/ folder
    scores = predict_proba(model, list_of_scripts)   # list[str] -> list[float] in [0, 1], 1 = malicious

Rules:
- No network access at inference time. No executing the scripts.
- Must run on CPU, < 2 s per script on average, with the packages in your requirements.txt.
- Inputs may be truncated, empty, or obfuscated differently from the training data. Never crash:
  return a score for every input.
"""
from pathlib import Path
import joblib

MODEL_PATH = Path(__file__).resolve().parent / "models" / "model.joblib"

def load_model(path: Path = MODEL_PATH):
    return joblib.load(path)

def predict_proba(model, scripts: list[str]) -> list[float]:
    scripts = [s if isinstance(s, str) else "" for s in scripts]
    return model.predict_proba(scripts)[:, 1].tolist()
