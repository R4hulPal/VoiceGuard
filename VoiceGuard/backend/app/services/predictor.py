import joblib
import numpy as np
from ..config import MODEL_PATH
from .audio import extract_audio_features

def model_is_ready():
    return MODEL_PATH.exists()

def predict_audio(file_path):
    if not model_is_ready():
        raise RuntimeError(
            "Model not trained. Add labelled files to dataset/real and dataset/fake, "
            "then follow the training command in README.md."
        )
    model = joblib.load(MODEL_PATH)
    vector = extract_audio_features(file_path).reshape(1, -1)
    probabilities = model.predict_proba(vector)[0]
    index = int(np.argmax(probabilities))
    return str(model.classes_[index]), round(float(probabilities[index]) * 100, 2)
