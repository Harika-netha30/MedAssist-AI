
from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.services.emotion_detection import analyze_facial_emotion

router = APIRouter(
    prefix="/api/emotion",
    tags=["Emotion-Aware Assistance"]
)


@router.post("/analyze-face")
async def analyze_face(image: UploadFile = File(...)):

    if image.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(
            status_code=400,
            detail="Please upload a JPG or PNG image."
        )

    image_bytes = await image.read()

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty."
        )

    if len(image_bytes) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Image size must be below 5 MB."
        )

    result = analyze_facial_emotion(image_bytes)

    return result
