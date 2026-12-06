import numpy as np
import librosa
from ..config import SAMPLE_RATE, MAX_AUDIO_SECONDS

def extract_audio_features(file_path):
    try:
        audio, sr = librosa.load(
            str(file_path), sr=SAMPLE_RATE, mono=True, duration=MAX_AUDIO_SECONDS
        )
    except Exception as exc:
        raise ValueError("Could not decode audio. Try a mono WAV file.") from exc

    if audio.size < SAMPLE_RATE // 2:
        raise ValueError("Audio is too short; upload at least 0.5 seconds.")
    if not np.isfinite(audio).all() or np.max(np.abs(audio)) < 1e-6:
        raise ValueError("Audio is silent or invalid.")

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
