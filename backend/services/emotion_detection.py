
from deepface import DeepFace
import tempfile
import os


def analyze_facial_emotion(image_bytes):

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".jpg"
        ) as temp_file:

            temp_file.write(image_bytes)
            temp_path = temp_file.name

        result = DeepFace.analyze(
            img_path=temp_path,
            actions=["emotion"],
            enforce_detection=True,
            detector_backend="opencv"
        )

        if isinstance(result, list):
            result = result[0]

        emotion_scores = {
            key: round(float(value), 2)
            for key, value in result["emotion"].items()
        }

        return {
            "success": True,
            "emotion": result["dominant_emotion"],
            "scores": emotion_scores,
            "message": "Facial expression analysis completed.",
            "disclaimer": (
                "Facial expression detection is informational only and "
                "does not constitute a psychological or medical diagnosis."
            )
        }

    except ValueError:
        return {
            "success": False,
            "message": "No face detected. Please position your face clearly."
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Emotion analysis failed: {str(error)}"
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
