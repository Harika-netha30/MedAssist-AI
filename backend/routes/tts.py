from fastapi import APIRouter, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import edge_tts
import tempfile
import os

router = APIRouter(
    prefix="/api/tts",
    tags=["Text to Speech"]
)


class TTSRequest(BaseModel):
    text: str
    language: str


VOICE_MAP = {
    "en-IN": "en-IN-NeerjaNeural",
    "hi-IN": "hi-IN-SwaraNeural",
    "te-IN": "te-IN-ShrutiNeural",
}


def _cleanup_temp_file(path: str):
    if path and os.path.exists(path):
        try:
            os.remove(path)
        except OSError:
            pass


@router.post("/speak")
async def speak_text(request: TTSRequest, background_tasks: BackgroundTasks):

    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty."
        )

    voice = VOICE_MAP.get(request.language)

    if not voice:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported language: {request.language}"
        )

    try:
        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3"
        )

        temp_path = temp_file.name
        temp_file.close()

        communicate = edge_tts.Communicate(
            request.text,
            voice
        )

        await communicate.save(temp_path)

        background_tasks.add_task(_cleanup_temp_file, temp_path)

        return FileResponse(
            temp_path,
            media_type="audio/mpeg",
            filename="medassist_response.mp3"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"TTS generation failed: {str(e)}"
        )