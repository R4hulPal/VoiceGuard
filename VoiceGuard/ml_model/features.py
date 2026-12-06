from pathlib import Path
import numpy as np
import librosa

SAMPLE_RATE = 16_000
MAX_SECONDS = 20

def extract_features(path: Path) -> np.ndarray:
    audio, sr = librosa.load(str(path), sr=SAMPLE_RATE, mono=True, duration=MAX_SECONDS)
    if audio.size < SAMPLE_RATE // 2 or not np.isfinite(audio).all():
        raise ValueError("Audio is too short or invalid")
    if np.max(np.abs(audio)) < 1e-6:
        raise ValueError("Audio is silent")
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=20)
    centroid = librosa.feature.spectral_centroid(y=audio, sr=sr)
    bandwidth = librosa.feature.spectral_bandwidth(y=audio, sr=sr)
    rolloff = librosa.feature.spectral_rolloff(y=audio, sr=sr)
    zcr = librosa.feature.zero_crossing_rate(audio)
    values = []
    for matrix in (mfcc, centroid, bandwidth, rolloff, zcr):
        values.extend(np.mean(matrix, axis=1).tolist())
        values.extend(np.std(matrix, axis=1).tolist())
    return np.asarray(values, dtype=np.float32)
