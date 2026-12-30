
import joblib
import pandas as pd
import re

# Load trained model
model = joblib.load("models/disease_model.pkl")

SYMPTOMS = [
    "Fever", "Cough", "Headache", "Fatigue", "Body Pain",
    "Sore Throat", "Runny Nose", "Sneezing", "Nausea",
    "Vomiting", "Stomach Pain", "Diarrhea", "Chills",
    "Dizziness", "Loss of Appetite", "Chest Pain",
    "Shortness of Breath", "Joint Pain", "Back Pain",
    "Skin Rash", "Eye Pain", "Burning Urination",
    "Frequent Urination", "Abdominal Pain", "Heartburn"
]

SYMPTOM_ALIASES = {
    "Fever": [
        "high temperature", "feverish", "fever", "temperature"
    ],
    "Cough": [
        "dry cough", "wet cough", "coughing", "cough"
    ],
    "Headache": [
        "headache", "head pain", "pain in my head"
    ],
    "Fatigue": [
        "fatigue", "tiredness", "exhaustion", "feeling tired",
        "feeling weak", "low energy"
    ],
    "Body Pain": [
        "body pain", "body aches", "body ache", "muscle pain",
        "muscle aches", "muscle soreness"
    ],
    "Sore Throat": [
        "sore throat", "throat pain", "painful throat",
        "scratchy throat"
    ],
    "Runny Nose": [
        "runny nose", "running nose", "nasal discharge",
        "nose is running"
    ],
    "Sneezing": [
        "sneezing continuously", "frequent sneezing",
        "sneezing", "sneeze"
    ],
    "Nausea": [
        "feeling nauseous", "nausea", "urge to vomit",
        "feeling sick", "vomiting sensation",
        "vomting sensation", "sensation of vomiting",
        "feel like vomiting", "feeling like vomiting",
        "feel like throwing up", "feeling like throwing up",
        "want to vomit", "about to vomit", "queasy",
        "feeling like puking", "feel like puking"
    ],
    "Vomiting": [
        "vomiting", "throwing up", "puking",
        "vomited", "threw up"
    ],
    "Stomach Pain": [
        "stomach pain", "stomach ache", "tummy pain",
        "abdominal discomfort", "pain in stomach"
    ],
    "Diarrhea": [
        "diarrhea", "loose motions", "loose motion",
        "loose stools", "watery stools"
    ],
    "Chills": [
        "chills", "shivering", "cold shivers", "feeling cold"
    ],
    "Dizziness": [
        "dizziness", "lightheaded", "feeling faint",
        "vertigo", "dizzy"
    ],
    "Loss of Appetite": [
        "loss of appetite", "no appetite",
        "reduced appetite", "not feeling hungry"
    ],
    "Chest Pain": [
        "chest pain", "chest discomfort",
        "pain in chest", "tightness in chest"
    ],
    "Shortness of Breath": [
        "shortness of breath", "breathing difficulty",
        "difficulty breathing", "breathlessness",
        "trouble breathing"
    ],
    "Joint Pain": [
        "joint pain", "painful joints",
        "aching joints", "joint aches"
    ],
    "Back Pain": [
        "back pain", "backache", "pain in back",
        "lower back pain"
    ],
    "Skin Rash": [
        "skin rash", "red spots on skin",
        "skin irritation", "itchy rash", "rash"
    ],
    "Eye Pain": [
        "eye pain", "pain in my eyes",
        "painful eyes", "eye discomfort"
    ],
    "Burning Urination": [
        "burning urination", "burning while urinating",
        "painful urination", "burning sensation while peeing"
    ],
    "Frequent Urination": [
        "frequent urination", "urinating frequently",
        "peeing frequently", "frequent trips to bathroom"
    ],
    "Abdominal Pain": [
        "abdominal pain", "lower abdominal pain",
        "pain in abdomen", "belly pain"
    ],
    "Heartburn": [
        "heartburn", "acid reflux",
        "burning sensation in chest", "acid indigestion"
    ]
}

NEGATION_WORDS = (
    r"no|not|without|don't|dont|doesn't|doesnt|"
    r"didn't|didnt|never|haven't|havent|hasn't|hasnt"
)

# Cold-related wording is tracked separately.
COLD_INDICATORS = [
    "common cold", "cold symptoms", "some cold",
    "got a cold", "have a cold", "having a cold",
    "feeling cold", "cold"
]


def contains_phrase(text, phrase):
    pattern = r"(?<!\w)" + re.escape(phrase.lower()) + r"(?!\w)"
    return re.search(pattern, text.lower()) is not None



def is_negated(text, phrase):
    # Check negation only within the same clause.
    clauses = re.split(
        r"[,;.!?]|\b(?:and|but|or|only|however)\b",
        text.lower()
    )

    for clause in clauses:
        if contains_phrase(clause, phrase):
            pattern = (
                r"\b(?:" + NEGATION_WORDS + r")\b"
                r"(?:\W+\w+){0,3}\W+"
                + re.escape(phrase.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, clause):
                return True

    return False


def extract_symptoms(text, vocabulary):
    found = []

    nausea_phrases = [
        "vomiting sensation",
        "vomting sensation",
        "sensation of vomiting",
        "feel like vomiting",
        "feeling like vomiting",
        "feel like throwing up",
        "feeling like throwing up",
        "urge to vomit",
        "about to vomit",
        "want to vomit",
        "feeling like puking",
        "feel like puking"
    ]

    nausea_context = any(
        contains_phrase(text, phrase)
        and not is_negated(text, phrase)
        for phrase in nausea_phrases
    )

    for symptom, aliases in vocabulary.items():
        for alias in aliases:

            # A sensation of vomiting is nausea,
            # not confirmed actual vomiting.
            if symptom == "Vomiting" and alias == "vomiting":
                if nausea_context:
                    continue

            if contains_phrase(text, alias):
                if not is_negated(text, alias):
                    found.append(symptom)
                    break

    return found


def analyze_symptoms(symptoms):

    if isinstance(symptoms, list):
        text = " ".join(str(item) for item in symptoms).lower()
    else:
        text = str(symptoms).lower()

    recognized = extract_symptoms(text, SYMPTOM_ALIASES)

    # Detect cold-related wording separately.
    cold_mentioned = any(
        contains_phrase(text, phrase)
        and not is_negated(text, phrase)
        for phrase in COLD_INDICATORS
    )

    if not recognized and not cold_mentioned:
        return "Insufficient Information", "Needs Review", [], []

    # Do not invent symptoms from the word cold.
    if not recognized:
        return "Insufficient Information", "Needs Review", [], []

    # Prepare model input.
    features = {symptom: 0 for symptom in SYMPTOMS}

    for symptom in recognized:
        features[symptom] = 1

    input_data = pd.DataFrame(
        [[features[symptom] for symptom in SYMPTOMS]],
        columns=SYMPTOMS
    )

    # Predict condition.
    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]
    confidence = float(max(probabilities))

    if confidence >= 0.75:
        risk = "Low"
    elif confidence >= 0.50:
        risk = "Moderate"
    else:
        risk = "Needs Review"

    return prediction, risk, recognized, []
