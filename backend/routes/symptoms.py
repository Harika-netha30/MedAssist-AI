
from fastapi import APIRouter
from pydantic import BaseModel

from symptom_checker import (
    analyze_symptoms,
    contains_phrase,
    is_negated,
    COLD_INDICATORS
)
from backend.services.explanation import get_health_explanation
from database import create_database, save_assessment


router = APIRouter(
    prefix="/api/symptoms",
    tags=["Symptom Checker"]
)


class SymptomRequest(BaseModel):
    symptoms: str
    username: str = ""


create_database()


EMERGENCY_KEYWORDS = [
    "chest pain",
    "chest discomfort",
    "pain in chest",
    "tightness in chest",
    "shortness of breath",
    "difficulty breathing",
    "breathing difficulty",
    "breathlessness",
    "trouble breathing"
]


def detect_emergency(symptoms):
    text = symptoms.lower()

    for keyword in EMERGENCY_KEYWORDS:
        if contains_phrase(text, keyword):
            if not is_negated(text, keyword):
                return True

    return False


def detect_cold_mentioned(symptoms):
    text = symptoms.lower()

    return any(
        contains_phrase(text, phrase)
        and not is_negated(text, phrase)
        for phrase in COLD_INDICATORS
    )


@router.post("/analyze")
def analyze(request: SymptomRequest):

    if not request.symptoms.strip():
        return {
            "success": False,
            "message": "Please enter your symptoms."
        }

    try:

        if detect_emergency(request.symptoms):

            return {
                "success": True,
                "emergency": True,
                "symptoms": request.symptoms,
                "condition": "Urgent Medical Evaluation Recommended",
                "risk": "High",
                "message": (
                    "Chest pain or breathing difficulty can indicate "
                    "a serious medical problem. Please seek immediate "
                    "medical attention. Call 112 (India emergency) or "
                    "your local emergency number if symptoms are severe or sudden."
                ),
                "disclaimer": (
                    "This system cannot assess or rule out medical emergencies."
                )
            }

        result = analyze_symptoms(request.symptoms)

        condition = str(result[0])
        risk = str(result[1])
        recognized_symptoms = result[2]
        unsupported_symptoms = result[3]

        cold_mentioned = detect_cold_mentioned(request.symptoms)

        if not recognized_symptoms:
            return {
                "success": False,
                "message": (
                    "We could not identify enough symptoms. "
                    "Please describe them more clearly."
                ),
                "symptoms": request.symptoms,
                "recognized_symptoms": [],
                "cold_mentioned": cold_mentioned,
                "unsupported_symptoms": unsupported_symptoms
            }

        explanation = get_health_explanation(
            condition,
            risk
        )

        if request.username.strip():
            save_assessment(
                username=request.username.strip(),
                symptoms=request.symptoms.strip(),
                disease=condition,
                risk=risk
            )

        return {
            "success": True,
            "emergency": False,
            "symptoms": request.symptoms,
            "recognized_symptoms": recognized_symptoms,
            "cold_mentioned": cold_mentioned,
            "unsupported_symptoms": unsupported_symptoms,
            "condition": condition,
            "risk": risk,
            "assessment": explanation,
            "disclaimer": (
                "This is an AI-generated preliminary assessment, "
                "not a medical diagnosis."
            )
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }
