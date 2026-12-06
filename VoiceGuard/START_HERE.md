# VoiceGuard — Start Here (Windows + VS Code)

This guide explains how to download, open, install, train, and run the complete VoiceGuard prototype. The source code is already separated into the correct files and folders. Do not combine all the code into one file: each file has a specific job and the folders/imports depend on this structure.

## 1. What this prototype does

1. You select an audio recording in the React website.
2. The website sends it to the local FastAPI backend.
3. The backend decodes the recording and extracts audio features.
4. A trained Random Forest model predicts `REAL` or `FAKE`.
5. The result is saved in a local SQLite history database and shown on the website.

**Important limitations:** This is an upload-based local prototype, not live-call or real-time phone-call detection. No trained model or dataset is included. You must add labelled audio and train the model before prediction will work. A model prediction is an estimate, not proof that a voice is genuine or fake.

## 2. Download the required software

Install these on Windows:

- **Python 3.11 (64-bit):** https://www.python.org/downloads/release/python-3119/  
  During installation, tick **Add python.exe to PATH**.
- **Node.js 20 LTS:** https://nodejs.org/en/download  
  This also installs `npm`.
- **Visual Studio Code:** https://code.visualstudio.com/download

After installing, close and reopen VS Code. Open VS Code Terminal → New Terminal and check:

```powershell
py --version
node --version
npm --version
```

Python should report 3.11.x. Node should report v20.x (a newer compatible LTS may also work).

## 3. Download and open the project

1. Download `VoiceGuard_Complete_Prototype.zip` from the ChatGPT message that provided it.
2. In Windows File Explorer, right-click the ZIP → **Extract All...**.
3. Extract it somewhere easy, for example `Desktop` or `Documents`.
4. Open VS Code → **File → Open Folder** → select the extracted **VoiceGuard** folder (the folder containing `backend`, `frontend`, and `ml_model`).
5. In VS Code, choose **Terminal → New Terminal**.

Your folder should look like this:

```text
VoiceGuard/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── routes/
│   │   │   └── detection.py
│   │   └── services/
│   │       ├── audio.py
│   │       └── predictor.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/ResultCard.jsx
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── dataset/
│   ├── real/
│   └── fake/
├── ml_model/
│   ├── features.py
│   └── train.py
├── documentation/
├── README.md
├── PROJECT_STRUCTURE.md
└── START_HERE.md
```

Keep these names and locations unchanged. Python imports and frontend commands rely on this structure.

## 4. Understand every source-code file

### Backend — Python / FastAPI

| File | What it does |
|---|---|
| `backend/requirements.txt` | Lists Python packages to install. |
| `backend/app/main.py` | Creates the FastAPI app and registers API routes. |
| `backend/app/config.py` | Stores project paths and upload settings. |
| `backend/app/database.py` | Creates and reads the SQLite detection-history database. |
| `backend/app/routes/detection.py` | Defines the upload/prediction and history API endpoints. |
| `backend/app/services/audio.py` | Reads uploaded audio and extracts the audio features used by the model. |
| `backend/app/services/predictor.py` | Loads the trained model and returns its prediction. |
| `backend/app/model_weights/` | Destination folder for the trained `.joblib` model. It is empty until you train. |
| `backend/app/uploads/` | Temporary/local upload storage used by the backend. |

### Frontend — React / Vite

| File | What it does |
|---|---|
| `frontend/package.json` | Lists JavaScript dependencies and run scripts. |
| `frontend/index.html` | Main HTML page loaded by the browser. |
| `frontend/vite.config.js` | Vite development-server configuration. |
| `frontend/src/main.jsx` | Starts React and loads the main app and CSS. |
| `frontend/src/App.jsx` | Main VoiceGuard interface, file selection, API request, and result display. |
| `frontend/src/components/ResultCard.jsx` | Displays the prediction result. |
| `frontend/src/styles.css` | Website layout, colors, spacing, and responsive styling. |

### Machine learning and data

| File/folder | What it does |
|---|---|
| `ml_model/features.py` | Extracts the same feature format used by model training. |
| `ml_model/train.py` | Reads the labelled dataset, trains/evaluates a Random Forest, and saves the model. |
| `dataset/real/` | Put genuine human-speech recordings here. |
| `dataset/fake/` | Put AI-generated or spoofed-speech recordings here. |
| `documentation/PROJECT_NOTES.md` | Short project explanation and viva/report notes. |
| `README.md` | Quick setup and usage reference. |
| `PROJECT_STRUCTURE.md` | Folder and component overview. |
| `.gitignore` | Prevents generated environments, datasets, and model files from being committed unnecessarily. |

## 5. Install backend packages (Terminal 1)

Make sure the VS Code terminal is at the **VoiceGuard project root**. Run these commands one by one:

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in that terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Start the backend:

```powershell
uvicorn app.main:app --reload
```

Keep this terminal open. Visit **http://127.0.0.1:8000/docs** in your browser to see the API documentation. The backend is running when the terminal shows that Uvicorn is running on port 8000.

## 6. Install and start frontend (Terminal 2)

In VS Code, click **Terminal → New Terminal** to open a second terminal. If it starts inside `backend`, go back to the project root and then enter `frontend`:

```powershell
cd ..
cd frontend
npm install
npm run dev
```

If the new terminal starts at the project root, use just:

```powershell
cd frontend
npm install
npm run dev
```

Keep this terminal open. Open the local URL printed by Vite, usually **http://localhost:5173**. You should now see the VoiceGuard website. Both terminals must remain running: one for the backend and one for the frontend.

## 7. Add audio samples and train the model

The ZIP intentionally does not contain a dataset or a trained model.

1. Collect audio files that you have permission to use and that are correctly labelled.
2. Copy genuine human speech into `dataset/real/`.
3. Copy AI-generated/spoofed speech into `dataset/fake/`.
4. Use a variety of speakers and recordings. For an initial experiment, aim for at least 30–50 clips per class; the training script requires at least 5 readable clips in each class.
5. Open a **third terminal** at the project root. Activate the backend environment and train:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
cd ..
python -m ml_model.train --data-dir dataset --output backend/app/model_weights/voiceguard_baseline.joblib
```

When training completes, confirm that this file exists:

`backend/app/model_weights/voiceguard_baseline.joblib`

If your PowerShell terminal is already in the project root, you can activate with `backend\.venv\Scripts\Activate.ps1` and run the training command directly.

Use the training metrics as an initial experiment only. If clips from the same speaker or same synthetic-voice generator appear in both training and test splits, evaluation can look better than real-world performance. For a stronger evaluation, keep speakers and generation sources separate between training and testing.

## 8. Test the project

1. Confirm the backend terminal is running Uvicorn.
2. Confirm the frontend terminal is running Vite.
3. Open the Vite URL in your browser.
4. Select a supported audio recording and submit it for analysis.
5. Review the predicted class and score shown by the app.
6. If the model is not found, complete Step 7 and restart the backend.

## 9. Common problems

- **`py` is not recognized:** Reinstall Python and enable “Add Python to PATH”; reopen VS Code.
- **`npm` is not recognized:** Install Node.js LTS; reopen VS Code.
- **PowerShell says scripts are disabled:** Use the `Set-ExecutionPolicy -Scope Process ...` command in Step 5.
- **`No module named ...`:** Confirm `.venv` is active in the backend terminal and run `pip install -r requirements.txt` from `backend`.
- **Frontend cannot connect to API:** Ensure the backend is running on port 8000 and frontend on the Vite URL. Do not close either terminal.
- **Model not ready / model file missing:** Add samples and run the training command in Step 7.
- **Audio decode error:** Try a clear WAV recording (mono is preferred) and check that the file is not corrupted.
- **Training says too few files:** Add at least five readable recordings in each dataset folder; more diverse recordings are recommended.

## 10. What to show in your project demonstration

- VoiceGuard website running locally.
- Uploading a genuine sample and showing the result.
- Uploading a synthetic sample and showing the result.
- API docs at `http://127.0.0.1:8000/docs`.
- Dataset folder organisation and the model-training command.
- Explain that this is a baseline prototype and live-call detection is future scope, not a current feature.

## 11. Important project boundary

Do not describe this version as a proven 95% accurate detector, a live-call detector, or a system that can guarantee authenticity. Performance depends on the quality, diversity, and size of your dataset and on evaluation design. Present measured results from your own training run only.
