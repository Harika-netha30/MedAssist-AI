from backend.services.knowledge.health_data import HEALTH_INFORMATION


def get_health_explanation(condition: str, risk: str):

    # Try exact condition match
    information = HEALTH_INFORMATION.get(condition)

    # If model returns an unexpected condition,
    # provide a safe generic response instead of crashing.
    if information is None:

        information = {
            "description": (
                "The AI model identified a possible health condition "
                "based on the reported symptoms. This is a preliminary "
                "assessment and not a medical diagnosis."
            ),

            "possible_causes": [
                "The reported symptoms may have multiple possible causes.",
                "Further clinical evaluation may be required."
            ],

            "common_symptoms": [],

            "self_care": [
                "Get adequate rest",
                "Stay hydrated",
                "Monitor your symptoms",
                "Seek professional advice if symptoms worsen"
            ],

            "nutrition": [
                "Maintain a balanced diet",
                "Drink sufficient fluids"
            ],

            "avoid": [
                "Self-diagnosing",
                "Self-prescribing medication",
                "Ignoring severe or worsening symptoms"
            ],

            "warning_signs": [
                "Difficulty breathing",
                "Severe or rapidly worsening symptoms",
                "Confusion or fainting",
                "Severe dehydration",
                "Severe chest or abdominal pain"
            ],

            "when_to_consult": (
                "Consult a qualified healthcare professional if symptoms "
                "persist, become severe, or you are concerned."
            ),

            "medication_information": (
                "This system does not prescribe medication. "
                "Consult a qualified doctor or pharmacist for medication advice."
            )
        }

    return {
        "condition": condition,
        "risk": risk,
        "description": information["description"],
        "possible_causes": information["possible_causes"],
        "common_symptoms": information.get("common_symptoms", []),
        "self_care": information["self_care"],
        "nutrition": information["nutrition"],
        "avoid": information["avoid"],
        "warning_signs": information["warning_signs"],
        "when_to_consult": information["when_to_consult"],
        "medication_information": information["medication_information"]
    }