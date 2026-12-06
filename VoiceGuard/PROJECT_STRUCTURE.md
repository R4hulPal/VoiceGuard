# Project structure and file purpose

```text
VoiceGuard/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── config.py               # Paths and upload constraints
│   │   ├── database.py             # SQLite detection history
│   │   ├── routes/detection.py     # Upload and history API
│   │   ├── services/audio.py       # Audio decoding and feature extraction
│   │   ├── services/predictor.py   # Load trained model and predict
│   │   └── model_weights/          # Trained model is saved here
│   └── requirements.txt            # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/ResultCard.jsx
│   │   ├── App.jsx                 # Main React screen
│   │   ├── main.jsx                # React entry point
│   │   └── styles.css              # UI styling
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── dataset/real/                   # Genuine speech files
├── dataset/fake/                   # Synthetic/spoofed speech files
├── ml_model/
│   ├── features.py                 # Training feature extraction
│   └── train.py                    # Model training and evaluation
└── documentation/PROJECT_NOTES.md # Report and viva notes
```

## How the files communicate
React uploads a file to FastAPI (`/api/detect`). FastAPI validates it, audio processing extracts features, the predictor loads the trained Random Forest model, SQLite stores the result, and JSON is returned to React.
