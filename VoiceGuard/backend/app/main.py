from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import MODEL_PATH
from .database import init_db
from .routes.detection import router

app = FastAPI(title="VoiceGuard API", description="Voice clone detection prototype", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def home():
    return {"message": "Welcome to VoiceGuard", "status": "Backend is running", "docs": "/docs"}

@app.get("/health")
def health():
    ready = MODEL_PATH.exists()
    return {
        "status": "healthy",
        "model_ready": ready,
        "message": "Model ready" if ready else "Train the model before detection"
    }

app.include_router(router)
