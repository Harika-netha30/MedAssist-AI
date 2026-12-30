# MedAssist AI

**Multimodal, Emotion-Aware and Multilingual Healthcare Assistance System**

MedAssist AI combines an ML-powered symptom checker, multilingual healthcare chatbot (English, Hindi, Telugu), medical report analyzer (text, PDF, and image OCR), voice input/TTS, facial emotion awareness, and an India-focused hospital & specialist finder.

> **Medical Disclaimer:** MedAssist AI provides informational and preliminary health guidance only. It does not replace professional medical diagnosis, treatment, or emergency care. For medical emergencies in India, call **112**.

---

## Architecture

- **Frontend:** Next.js 16, React 19, TypeScript, Tailwind CSS, Leaflet (`frontend/`)
- **Backend:** Python 3.10+, FastAPI, Uvicorn (`backend/main.py`)
- **Database:** Supabase PostgreSQL (`DATABASE_URL` with `ThreadedConnectionPool`) with automatic local SQLite fallback (`medassist.db`)
- **ML & AI:**
  - Symptom Prediction: Random Forest (`models/disease_model.pkl`, 25-feature model) with negation handling
  - Emotion Detection: DeepFace (`backend/services/emotion_detection.py`)
  - Report Processing: `pypdf` + Tesseract OCR (`eng+hin+tel`)
  - Voice: `edge-tts` (`en-IN-NeerjaNeural`, `hi-IN-SwaraNeural`, `te-IN-ShrutiNeural`) + Browser `SpeechRecognition`
  - Hospitals & Specialists: Nominatim geocoding + Overpass API + Haversine distance + Min-Heap ranking

---

## Local Development

### 1. Backend Setup

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
cp backend/.env.example .env
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Frontend runs on `http://localhost:3000` and Backend runs on `http://localhost:8000`.

---

## Environment Variables

### Backend (`.env` / Render)
| Variable | Description |
|---|---|
| `DATABASE_URL` | Supabase PostgreSQL connection string (leave unset for local SQLite) |
| `SUPABASE_URL` | Supabase Project URL |
| `SUPABASE_SECRET_KEY` | Supabase Secret / Service Role key (backend only) |
| `CORS_ORIGINS` | Comma-separated allowed frontend origins (e.g. `https://your-app.vercel.app`) |
| `ADMIN_SECRET_KEY` | Secret key for signing admin session tokens |
| `ADMIN_USERNAME` | Admin login username |
| `ADMIN_PASSWORD` | Admin login password |
| `TESSERACT_CMD` | Optional path to Tesseract binary |

### Frontend (`frontend/.env.local` / Vercel)
| Variable | Description |
|---|---|
| `NEXT_PUBLIC_API_URL` | Production backend URL (e.g. `https://medassist-ai-backend.onrender.com`) |
| `NEXT_PUBLIC_SUPABASE_URL` | Supabase Project URL |
| `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` | Supabase Publishable / Anon key |

---

## Supabase PostgreSQL Migration

1. Set `DATABASE_URL` in `.env` (or export it in your shell).
2. Run the idempotent migration script (automatically creates schema, enables RLS, hashes any legacy plaintext passwords, migrates all rows, resets sequences, and verifies counts):

```bash
python database/migrate_sqlite_to_postgres.py
```

3. Alternatively, apply `database/schema_postgres.sql` directly in the Supabase SQL Editor.

---

## Docker

```bash
docker compose up --build
```

---

## API Endpoints

- `GET /api/health` — Service & database health check
- `POST /api/auth/register` — Register user (PBKDF2-SHA256 hashed password)
- `POST /api/auth/login` — User login & bearer token session
- `POST /api/auth/logout` — Invalidate session token
- `POST /api/symptoms/analyze` — Symptom analysis & emergency escalation (112)
- `POST /api/chatbot/ask` — Multilingual healthcare chatbot
- `POST /api/report/analyze` — Analyze pasted report text
- `POST /api/report/upload-pdf` — Extract & analyze PDF report
- `POST /api/report/upload-image` — OCR & analyze report image (`eng+hin+tel`)
- `POST /api/tts/speak` — Text-to-Speech MP3 (`en-IN`, `hi-IN`, `te-IN`)
- `POST /api/emotion/analyze-face` — Facial expression analysis (JPG/PNG, max 5 MB)
- `POST /api/hospitals/search` & `/api/hospitals/nearest` — Nearby hospitals (5–50 km)
- `POST /api/hospitals/specialists/search` & `/api/hospitals/specialists/nearest` — Specialist search
- `GET /api/history/me` — Authenticated user activity & assessment history
- `POST /api/admin/login`, `GET /api/admin/overview`, `GET /api/admin/users` — Protected admin endpoints

---

## Deployment

### Backend (Render)
- Connect GitHub repository and use `render.yaml` (Docker runtime, includes Tesseract OCR + OpenCV dependencies) or Python runtime with `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`.
- Set `DATABASE_URL`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `CORS_ORIGINS`, `ADMIN_SECRET_KEY`, `ADMIN_USERNAME`, `ADMIN_PASSWORD`.

### Frontend (Vercel)
- Import repository in Vercel with **Root Directory** set to `frontend`.
- Set `NEXT_PUBLIC_API_URL` to your Render backend URL.
- Deploy.
