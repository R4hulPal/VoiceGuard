# 🎙️ VoiceGuard – AI-Based Voice Clone Detection System

VoiceGuard is an AI-based audio detection project designed to analyze uploaded audio files and classify them as **Real (Genuine)** or **Fake (AI-Generated / Synthetic)**.

The project aims to demonstrate how machine learning and audio feature extraction can help identify potentially synthetic voices.

## 🚀 Features

- Upload audio files for analysis.
- Detect real and AI-generated audio.
- Extract audio features for machine learning.
- Display prediction results through a web interface.
- Store and view previous detection history.
- REST API integration using FastAPI.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Machine Learning and backend development |
| React.js | Frontend user interface |
| FastAPI | Backend REST API |
| Scikit-learn | Machine Learning model |
| Librosa | Audio processing and feature extraction |
| NumPy | Numerical computations |
| SQLite | Detection history storage |
| Vite | Frontend development environment |

## ⚙️ Project Workflow

1. User uploads an audio file.
2. Backend receives the uploaded audio.
3. Audio preprocessing and feature extraction are performed.
4. Extracted features are passed to the trained machine learning model.
5. The model predicts whether the audio is Real or Fake.
6. Results are displayed on the frontend.

## 📁 Project Structure

```text
VoiceGuard/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── main.py
│   │   ├── database.py
│   │   └── config.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   └── styles.css
│   └── package.json
│
├── dataset/
│   ├── real/
│   └── fake/
│
├── ml_model/
│   ├── features.py
│   └── train.py
│
├── documentation/
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/R4hulPal/VoiceGuard.git
cd VoiceGuard/VoiceGuard
```

### 2. Backend Setup

```bash
cd backend
python -m venv .venv
```

Activate virtual environment:

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start backend:

```bash
python -m uvicorn app.main:app --reload
```

Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd VoiceGuard/frontend
npm install
npm run dev
```

Frontend URL: http://localhost:5173

## 🧪 Dataset

The project uses two categories of audio samples:

- **Real:** Genuine human voice recordings.
- **Fake:** AI-generated or synthetic voice samples.

The included audio samples are intended for project testing and demonstration.

## 🎯 Project Objective

The main objective of VoiceGuard is to explore machine learning techniques for identifying synthetic voice recordings and understanding audio-based spoof detection.

## ⚠️ Limitations

- Detection performance depends on the quality and diversity of training data.
- Unseen AI voice generators and audio conditions may affect predictions.
- The prediction should not be treated as definitive proof of audio authenticity.
- This is an educational prototype, not a production-grade forensic system.

## 👨‍💻 Developer

**Rahul Pal**

B.Tech Computer Science and Engineering  
GitHub: [R4hulPal](https://github.com/R4hulPal)

---

⭐ If you find this project interesting, consider giving it a star!
