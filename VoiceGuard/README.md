# VoiceGuard — Complete Prototype

This is a local upload-based prototype. It is **not live-call detection** and it does not include a pre-trained detector or dataset. Add labelled audio to `dataset/real` and `dataset/fake`, train the baseline, then analyse recordings. The model score is not proof of authenticity.

## Requirements
Python 3.10/3.11, Node.js 20 LTS, VS Code.

## Windows setup
### Backend (Terminal 1)
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```
If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
API docs: http://127.0.0.1:8000/docs

### Frontend (Terminal 2, project root)
```powershell
cd frontend
npm install
npm run dev
```
Open the Vite URL, normally http://localhost:5173.

## Train the model
Put permitted, correctly labelled recordings in:
- `dataset/real/` — genuine human speech
- `dataset/fake/` — AI-generated / spoofed speech

Aim for at least 30–50 diverse clips per class for an initial experiment. The script requires at least 5 readable clips in each class.

From the project root, with the backend virtual environment active:
```powershell
python -m ml_model.train --data-dir dataset --output backend/app/model_weights/voiceguard_baseline.joblib
```
The script reports metrics on a held-out random split. Keep speakers and generation sources separate between train/test where possible; otherwise results may be overoptimistic. Do not claim a fixed accuracy.

## Troubleshooting
- `py` not found: install Python and enable Add Python to PATH.
- `npm` not found: install Node.js LTS and reopen VS Code.
- Decode error: convert audio to mono WAV and retry.
- Model not ready: add labelled audio and run training.
