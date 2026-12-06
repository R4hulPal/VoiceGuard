from pathlib import Path
from tempfile import NamedTemporaryFile
from fastapi import APIRouter, UploadFile, File, HTTPException
from ..config import ALLOWED_EXTENSIONS, MAX_UPLOAD_BYTES
from ..database import save_detection, recent_detections
from ..services.predictor import predict_audio

router = APIRouter(prefix="/api", tags=["Voice detection"])

@router.post("/detect")
async def detect(file: UploadFile = File(...)):
    filename = Path(file.filename or "audio.wav").name
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, "Unsupported audio type. WAV is recommended.")
    content = await file.read(MAX_UPLOAD_BYTES + 1)
    if not content:
        raise HTTPException(400, "Empty file.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Maximum upload size is 15 MB.")

    temp_path = None
    try:
        with NamedTemporaryFile(delete=False, suffix=ext) as temp:
            temp.write(content)
            temp_path = temp.name
        label, score = predict_audio(temp_path)
        record_id = save_detection(filename, label, score)
        return {
            "id": record_id,
            "filename": filename,
            "prediction": label,
            "confidence": score,
            "note": "Baseline model estimate only; not proof of authenticity."
        }
    except RuntimeError as exc:
        raise HTTPException(503, str(exc))
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    finally:
        if temp_path:
            Path(temp_path).unlink(missing_ok=True)

@router.get("/history")
def history():
    return recent_detections()
