import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

from backend.routes.symptoms import router as symptoms_router
from backend.routes.chatbot import router as chatbot_router
from backend.routes.report import router as report_router
from backend.routes.auth import router as auth_router
from backend.routes.tts import router as tts_router
from backend.routes.emotion import router as emotion_router
from backend.routes.hospital import router as hospital_router
from backend.routes.history import router as history_router
from backend.routes.admin import router as admin_router
from db_config import is_postgres


app = FastAPI(
    title="MedAssist AI API",
    description="Multimodal, Emotion-Aware and Multilingual Healthcare Assistance System",
    version="2.0.0"
)

raw_origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:3000,http://127.0.0.1:3000"
)
allowed_origins = [
    origin.strip().rstrip("/")
    for origin in raw_origins.split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(symptoms_router)
app.include_router(chatbot_router)
app.include_router(report_router)
app.include_router(auth_router)
app.include_router(tts_router)
app.include_router(emotion_router)
app.include_router(hospital_router)
app.include_router(history_router)
app.include_router(admin_router)


@app.get("/")
def root():
    return {
        "message": "MedAssist AI Backend is running",
        "version": "2.0.0",
        "status": "online"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "MedAssist AI",
        "database": "postgresql" if is_postgres() else "sqlite"
    }
