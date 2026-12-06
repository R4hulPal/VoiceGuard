import argparse
from pathlib import Path
import sys
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from ml_model.features import extract_features

EXTENSIONS = {".wav", ".mp3", ".ogg", ".flac", ".m4a"}

def main():
    parser = argparse.ArgumentParser(description="Train VoiceGuard baseline classifier")
    parser.add_argument("--data-dir", type=Path, default=Path("dataset"))
    parser.add_argument("--output", type=Path, default=Path("backend/app/model_weights/voiceguard_baseline.joblib"))
    args = parser.parse_args()

    features, labels = [], []
    for label in ("real", "fake"):
        folder = args.data_dir / label
        if not folder.exists():
            print(f"Missing folder: {folder}")
            sys.exit(1)
        audio_files = [p for p in folder.rglob("*") if p.suffix.lower() in EXTENSIONS]
        print(f"{label}: {len(audio_files)} audio files")
        for path in audio_files:
            try:
                features.append(extract_features(path))
                labels.append(label)
            except Exception as exc:
                print(f"Skipping {path.name}: {exc}")

    if labels.count("real") < 5 or labels.count("fake") < 5:
        print("Need at least 5 readable audio files in EACH class.")
        sys.exit(1)

    X, y = np.vstack(features), np.asarray(labels)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = make_pipeline(
        StandardScaler(),
        RandomForestClassifier(n_estimators=300, class_weight="balanced",
                               random_state=42, min_samples_leaf=2)
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print("Held-out accuracy:", round(accuracy_score(y_test, pred) * 100, 2), "%")
    print(classification_report(y_test, pred))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, pred))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, args.output)
    print("Saved model:", args.output.resolve())
    print("Evaluate on independent speakers/sources before reporting performance.")

if __name__ == "__main__":
    main()
