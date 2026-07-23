
def analyze_symptoms(symptoms):

    """
    Analyze the selected symptoms
    and return a possible condition
    with a risk level.
    """


    # Convert symptoms to lowercase
    # for easier comparison

    symptoms_lower = [
        symptom.lower()
        for symptom in symptoms
    ]


    # =========================
    # FLU / COMMON COLD
    # =========================

    if (
        "fever" in symptoms_lower
        and "cough" in symptoms_lower
    ):

        disease = "Flu / Common Cold"

        risk = "Moderate"


    # =========================
    # MIGRAINE
    # =========================

    elif (
        "headache" in symptoms_lower
        and "nausea" in symptoms_lower
    ):

        disease = "Possible Migraine"

        risk = "Moderate"


    # =========================
    # GASTRIC PROBLEM
    # =========================

    elif (
        "stomach pain" in symptoms_lower
        or "nausea" in symptoms_lower
        or "vomiting" in symptoms_lower
    ):

        disease = "Possible Gastric Issue"

        risk = "Moderate"


    # =========================
    # FATIGUE / BODY PAIN
    # =========================

    elif (
        "fatigue" in symptoms_lower
        and "body pain" in symptoms_lower
    ):

        disease = "General Viral Infection"

        risk = "Moderate"


    # =========================
    # SORE THROAT
    # =========================

    elif (
        "sore throat" in symptoms_lower
        and "cough" in symptoms_lower
    ):

        disease = "Possible Throat Infection"

        risk = "Moderate"


    # =========================
    # FEVER ONLY
    # =========================

    elif "fever" in symptoms_lower:

        disease = "Fever-related Condition"

        risk = "Moderate"


    # =========================
    # HEADACHE ONLY
    # =========================

    elif "headache" in symptoms_lower:

        disease = "Possible Headache / Migraine"

        risk = "Low"


    # =========================
    # DEFAULT
    # =========================

    else:

        disease = "General Health Concern"

        risk = "Low"


    return disease, risk

