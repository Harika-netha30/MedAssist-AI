
from fastapi import APIRouter
from pydantic import BaseModel

from chatbot import get_response

router = APIRouter(
    prefix="/api/chatbot",
    tags=["AI Chatbot"]
)


class ChatRequest(BaseModel):
    message: str


def detect_emotion(message: str):

    text = message.lower()

    emotions = {
        "happy": [
            "happy", "good", "great", "excited",
            "wonderful", "thank you", "awesome"
        ],
        "sad": [
            "sad", "lonely", "cry", "unhappy",
            "depressed", "upset"
        ],
        "stressed": [
            "stress", "anxiety", "worried",
            "tension", "fear", "nervous", "pressure"
        ],
        "angry": [
            "angry", "irritated", "frustrated",
            "annoyed", "furious"
        ]
    }

    for emotion, keywords in emotions.items():
        if any(word in text for word in keywords):
            return emotion

    return "neutral"


@router.post("/ask")
def ask_chatbot(request: ChatRequest):

    if not request.message.strip():
        return {
            "success": False,
            "message": "Please enter a message."
        }

    try:
        emotion = detect_emotion(request.message)

        response = get_response(request.message)

        return {
            "success": True,
            "message": request.message,
            "emotion": emotion,
            "response": response,
            "disclaimer": (
                "This chatbot provides general health information only "
                "and is not a substitute for professional medical advice. "
                "For medical emergencies in India, call 112."
            )
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }
