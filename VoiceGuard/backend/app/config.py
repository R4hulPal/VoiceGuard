from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_DIR = Path(__file__).resolve().parent
MODEL_PATH = APP_DIR / "model_weights" / "voiceguard_baseline.joblib"
DATABASE_PATH = APP_DIR / "voiceguard.db"
MAX_UPLOAD_BYTES = 15 * 1024 * 1024
ALLOWED_EXTENSIONS = {".wav", ".mp3", ".ogg", ".flac", ".m4a"}
SAMPLE_RATE = 16_000
MAX_AUDIO_SECONDS = 20
