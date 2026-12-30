def analyze_symptoms(symptoms):

    """
    Analyze the selected symptoms
    and return a possible condition
    with a risk level.
    """

    # Convert symptoms to lowercase
    symptoms_lower = [
        symptom.lower().strip()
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
    # DIARRHEA / DIGESTIVE ISSUE
    # =========================

    elif (
        "diarrhea" in symptoms_lower
        and "stomach pain" in symptoms_lower
    ):

        disease = "Possible Digestive Infection"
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
    # COLD / RUNNY NOSE
    # =========================

    elif (
        "cold" in symptoms_lower
        or "runny nose" in symptoms_lower
    ):

        disease = "Possible Common Cold"
        risk = "Low"

    # =========================
    # DIZZINESS
    # =========================

    elif "dizziness" in symptoms_lower:

        disease = "Possible Dizziness-related Condition"
        risk = "Low"

    # =========================
    # DEHYDRATION
    # =========================

    elif (
        "dehydration" in symptoms_lower
        or "excessive thirst" in symptoms_lower
    ):

        disease = "Possible Dehydration"
        risk = "Moderate"

    # =========================
    # CONSTIPATION
    # =========================

    elif "constipation" in symptoms_lower:

        disease = "Possible Constipation"
        risk = "Low"

    # =========================
    # CHEST PAIN
    # =========================

    elif "chest pain" in symptoms_lower:

        disease = "Chest Pain - Medical Evaluation Recommended"
        risk = "High"

    # =========================
    # BREATHING DIFFICULTY
    # =========================

    elif (
        "shortness of breath" in symptoms_lower
        or "breathing difficulty" in symptoms_lower
    ):

        disease = "Breathing Difficulty - Medical Evaluation Recommended"
        risk = "High"

    # =========================
    # JOINT PAIN
    # =========================

    elif "joint pain" in symptoms_lower:

        disease = "Possible Joint-related Condition"
        risk = "Low"

    # =========================
    # BACK PAIN
    # =========================

    elif "back pain" in symptoms_lower:

        disease = "Possible Musculoskeletal Condition"
        risk = "Low"

    # =========================
    # SKIN RASH
    # =========================

    elif "skin rash" in symptoms_lower:

        disease = "Possible Skin-related Condition"
        risk = "Low"

    # =========================
    # LOSS OF APPETITE
    # =========================

    elif "loss of appetite" in symptoms_lower:

        disease = "Possible General Health Condition"
        risk = "Low"

    # =========================
    # WEAKNESS
    # =========================

    elif "weakness" in symptoms_lower:

        disease = "Possible General Weakness"
        risk = "Low"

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
    # COUGH ONLY
    # =========================

    elif "cough" in symptoms_lower:

        disease = "Possible Respiratory Condition"
        risk = "Low"

    # =========================
    # NAUSEA ONLY
    # =========================

    elif "nausea" in symptoms_lower:

        disease = "Possible Gastric Issue"
        risk = "Low"

    # =========================
    # VOMITING ONLY
    # =========================

    elif "vomiting" in symptoms_lower:

        disease = "Possible Gastric Issue"
        risk = "Moderate"

    # =========================
    # BODY PAIN ONLY
    # =========================

    elif "body pain" in symptoms_lower:

        disease = "Possible Viral / Musculoskeletal Condition"
        risk = "Low"

    # =========================
    # DEFAULT
    # =========================

    else:

        disease = "General Health Concern"
        risk = "Low"

    return disease, risk