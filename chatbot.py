from symptom_checker import analyze_symptoms


# =========================================================
# SYMPTOM KEYWORDS
# =========================================================

SYMPTOM_KEYWORDS = {

    # -----------------------------------------------------
    # FEVER
    # -----------------------------------------------------

    "Fever": [
        "fever",
        "high temperature",
        "temperature",
        "having fever",
        "got fever",

        "बुखार",
        "बुखार है",
        "बुखार होना",
        "तेज बुखार",
        "ज्वर",

        "జ్వరం",
        "జ్వరము",
        "జ్వరం వచ్చింది",
        "జ్వరం ఉంది",
        "జ్వరం వస్తోంది",
        "తీవ్ర జ్వరం",
    ],

    # -----------------------------------------------------
    # COUGH
    # -----------------------------------------------------

    "Cough": [
        "cough",
        "coughing",
        "dry cough",

        "खांसी",
        "खाँसी",
        "खांसी है",
        "खाँसी है",

        "దగ్గు",
        "దగ్గు ఉంది",
        "దగ్గు వస్తోంది",
        "దగ్గుతున్నాను",
    ],

    # -----------------------------------------------------
    # HEADACHE
    # -----------------------------------------------------

    "Headache": [
        "headache",
        "head pain",
        "pain in head",

        "सिर दर्द",
        "सिर में दर्द",
        "सिर दर्द है",

        "తలనొప్పి",
        "తల నొప్పి",
        "తలనొప్పిగా ఉంది",
        "తల నొప్పిగా ఉంది",
    ],

    # -----------------------------------------------------
    # FATIGUE
    # -----------------------------------------------------

    "Fatigue": [
        "fatigue",
        "tired",
        "tiredness",
        "very tired",
        "feeling tired",
        "weakness",
        "feeling weak",

        "थकान",
        "थकावट",
        "बहुत थकान",
        "कमजोरी",

        "అలసట",
        "అలసటగా ఉంది",
        "చాలా అలసట",
        "బలహీనంగా ఉంది",
        "బలహీనత",
    ],

    # -----------------------------------------------------
    # BODY PAIN
    # -----------------------------------------------------

    "Body Pain": [
        "body pain",
        "body ache",
        "body aches",
        "muscle pain",
        "pain all over body",
        "whole body pain",

        "शरीर में दर्द",
        "शरीर दर्द",
        "पूरे शरीर में दर्द",
        "बदन दर्द",
        "बदन में दर्द",

        "ఒళ్ళు నొప్పులు",
        "ఒంటి నొప్పులు",
        "ఒంటినొప్పులు",
        "ఒళ్ళు నొప్పిగా ఉంది",
        "ఒంటి నొప్పిగా ఉంది",
        "శరీరం నొప్పి",
        "శరీర నొప్పి",
        "శరీరం అంతా నొప్పి",
        "శరీరం మొత్తం నొప్పిగా ఉంది",
        "మొత్తం ఒళ్ళు నొప్పులు",
    ],

    # -----------------------------------------------------
    # SORE THROAT
    # -----------------------------------------------------

    "Sore Throat": [
        "sore throat",
        "throat pain",
        "pain in throat",
        "throat irritation",

        "गले में दर्द",
        "गला दर्द",
        "गले में खराश",
        "गला खराब",

        "గొంతు నొప్పి",
        "గొంతు మంట",
        "గొంతు నొప్పిగా ఉంది",
        "గొంతులో నొప్పి",
        "గొంతు గరగరగా ఉంది",
    ],

    # -----------------------------------------------------
    # RUNNY NOSE / COLD
    # -----------------------------------------------------

    "Runny Nose": [
        "runny nose",
        "running nose",
        "nose running",
        "cold",
        "blocked nose",
        "stuffy nose",

        "नाक बहना",
        "नाक बह रही है",
        "जुकाम",
        "सर्दी",
        "नाक बंद",

        "ముక్కు కారడం",
        "ముక్కు కారుతోంది",
        "ముక్కు కారుతుంది",
        "జలుబు",
        "ముక్కు దిబ్బడ",
        "ముక్కు మూసుకుపోయింది",
    ],

    # -----------------------------------------------------
    # SNEEZING
    # -----------------------------------------------------

    "Sneezing": [
        "sneezing",
        "sneeze",
        "sneezes",

        "छींक",
        "छींकना",
        "छींक आना",
        "बहुत छींक",

        "తుమ్ములు",
        "తుమ్మడం",
        "తుమ్ములు వస్తున్నాయి",
        "తుమ్ముతున్నాను",
        "చాలా తుమ్ములు",
    ],

    # -----------------------------------------------------
    # NAUSEA
    # -----------------------------------------------------

    "Nausea": [
        "nausea",
        "feeling nauseous",
        "nauseous",
        "queasy",
        "feeling like vomiting",

        "जी मिचलाना",
        "मतली",
        "उल्टी जैसा लगना",
        "जी घबराना",

        "వికారం",
        "వాంతి వచ్చినట్లు",
        "వాంతి వస్తున్నట్లు",
        "వికారం గా ఉంది",
        "వాంతి లాగా అనిపిస్తోంది",
    ],

    # -----------------------------------------------------
    # VOMITING
    # -----------------------------------------------------

    "Vomiting": [
        "vomiting",
        "vomit",
        "throwing up",
        "throw up",
        "vomited",

        "उल्टी",
        "उल्टी होना",
        "उल्टी हो रही है",
        "उल्टी आ रही है",

        "వాంతులు",
        "వాంతి",
        "వాంతులు అవుతున్నాయి",
        "వాంతులు వస్తున్నాయి",
        "వాంతి అవుతోంది",
        "వాంతి వస్తోంది",
        "వాంతి అవుతున్నాను",
    ],

    # -----------------------------------------------------
    # STOMACH PAIN
    # -----------------------------------------------------

    "Stomach Pain": [
        "stomach pain",
        "stomach ache",
        "pain in stomach",

        "पेट दर्द",
        "पेट में दर्द",
        "पेट दर्द है",
        "पेट में दर्द है",

        "కడుపు నొప్పి",
        "కడుపులో నొప్పి",
        "కడుపు నొప్పిగా ఉంది",
        "కడుపులో నొప్పిగా ఉంది",
    ],

    # -----------------------------------------------------
    # DIARRHEA
    # -----------------------------------------------------

    "Diarrhea": [
        "diarrhea",
        "diarrhoea",
        "loose motion",
        "loose motions",
        "loose stools",

        "दस्त",
        "दस्त होना",
        "लूज मोशन",
        "बार बार दस्त",

        "విరేచనాలు",
        "విరేచనాలు అవుతున్నాయి",
        "లూజ్ మోషన్స్",
        "లూజ్ మోషన్",
        "నీళ్ల విరేచనాలు",
    ],

    # -----------------------------------------------------
    # CHILLS
    # -----------------------------------------------------

    "Chills": [
        "chills",
        "shivering",
        "shivering chills",
        "feeling cold",

        "ठंड लगना",
        "कंपकंपी",
        "कांपना",
        "ठंड लग रही है",

        "చలి",
        "చలి వేస్తోంది",
        "వణుకు",
        "వణుకుతోంది",
        "వణుకు వస్తోంది",
    ],

    # -----------------------------------------------------
    # DIZZINESS
    # -----------------------------------------------------

    "Dizziness": [
        "dizziness",
        "dizzy",
        "feeling dizzy",
        "lightheaded",
        "head spinning",

        "चक्कर",
        "चक्कर आना",
        "चक्कर आ रहा है",
        "सिर घूमना",
        "सिर घूम रहा है",

        "తల తిరగడం",
        "తల తిరుగుతోంది",
        "తల తిరుగుతుంది",
        "తల తిరుగుతున్నట్లు ఉంది",
        "తల తిరుగుతున్నాయి",
        "తల తిరుగుతున్నాను",
    ],

    # -----------------------------------------------------
    # LOSS OF APPETITE
    # -----------------------------------------------------

    "Loss of Appetite": [
        "loss of appetite",
        "no appetite",
        "not hungry",
        "loss of hunger",
        "no hunger",

        "भूख नहीं लगना",
        "भूख कम लगना",
        "भूख नहीं है",
        "भूख नहीं लग रही",

        "ఆకలి లేకపోవడం",
        "ఆకలి తగ్గడం",
        "ఆకలి లేదు",
        "ఆకలి వేయడం లేదు",
        "ఆకలి లేకుండా ఉంది",
    ],

    # -----------------------------------------------------
    # CHEST PAIN
    # -----------------------------------------------------

    "Chest Pain": [
        # English
        "chest pain",
        "pain in chest",
        "chest hurts",
        "pain around chest",
        "pain on chest",

        # Hindi
        "सीने में दर्द",
        "सीने का दर्द",
        "सीने में दर्द है",
        "छाती में दर्द",
        "छाती दर्द",
        "छाती में दर्द है",

        # Telugu - different commonly typed spellings
        "చాతి నొప్పి",
        "చాతి నొప్పిగా ఉంది",
        "చాతిలో నొప్పి",
        "చాతిలో నొప్పిగా ఉంది",

        "ఛాతి నొప్పి",
        "ఛాతి నొప్పిగా ఉంది",
        "ఛాతిలో నొప్పి",
        "ఛాతిలో నొప్పిగా ఉంది",

        "ఛాతీ నొప్పి",
        "ఛాతీ నొప్పిగా ఉంది",
        "ఛాతీలో నొప్పి",
        "ఛాతీలో నొప్పిగా ఉంది",

        "గుండెలో నొప్పి",
        "గుండె నొప్పి",
        "గుండెలో నొప్పిగా ఉంది",
        "గుండెల్లో నొప్పి",
        "గుండెల్లో నొప్పిగా ఉంది",
    ],

    # -----------------------------------------------------
    # SHORTNESS OF BREATH
    # -----------------------------------------------------

    "Shortness of Breath": [
        "shortness of breath",
        "breathing difficulty",
        "difficulty breathing",
        "breathlessness",
        "trouble breathing",
        "cannot breathe",
        "hard to breathe",

        "सांस लेने में कठिनाई",
        "सांस लेने में दिक्कत",
        "सांस फूलना",
        "सांस लेने में परेशानी",
        "सांस नहीं आना",

        "శ్వాస తీసుకోవడంలో ఇబ్బంది",
        "శ్వాస తీసుకోవడంలో కష్టం",
        "ఊపిరి తీసుకోవడం కష్టం",
        "ఊపిరి తీసుకోవడంలో ఇబ్బంది",
        "ఊపిరి ఆడటం లేదు",
        "శ్వాస తీసుకోవడం కష్టంగా ఉంది",
    ],

    # -----------------------------------------------------
    # JOINT PAIN
    # -----------------------------------------------------

    "Joint Pain": [
        "joint pain",
        "joints pain",
        "pain in joints",

        "जोड़ों में दर्द",
        "जोड़ों का दर्द",

        "జోడ్ల నొప్పి",
        "కీళ్ల నొప్పి",
        "కీళ్లలో నొప్పి",
        "కీళ్ల నొప్పిగా ఉంది",
        "జాయింట్ల నొప్పి",
    ],

    # -----------------------------------------------------
    # BACK PAIN
    # -----------------------------------------------------

    "Back Pain": [
        "back pain",
        "pain in back",
        "lower back pain",

        "कमर दर्द",
        "पीठ दर्द",
        "पीठ में दर्द",
        "कमर में दर्द",

        "వెన్ను నొప్పి",
        "వెన్నులో నొప్పి",
        "నడుము నొప్పి",
        "నడుములో నొప్పి",
        "వెన్ను నొప్పిగా ఉంది",
    ],

    # -----------------------------------------------------
    # SKIN RASH
    # -----------------------------------------------------

    "Skin Rash": [
        "skin rash",
        "rash",
        "skin irritation",
        "red rash",
        "skin redness",

        "त्वचा पर चकत्ते",
        "दाने",
        "त्वचा पर दाने",
        "लाल चकत्ते",
        "त्वचा में जलन",

        "చర్మంపై దద్దుర్లు",
        "దద్దుర్లు",
        "చర్మంపై దద్దుర్లు వచ్చాయి",
        "చర్మంపై దద్దుర్లు ఉన్నాయి",
        "చర్మం ఎర్రగా ఉంది",
        "చర్మంలో మంట",
    ],

    # -----------------------------------------------------
    # EYE PAIN
    # -----------------------------------------------------

    "Eye Pain": [
        "eye pain",
        "pain in eye",
        "eyes pain",
        "pain in eyes",

        "आंख में दर्द",
        "आँख में दर्द",
        "आंखों में दर्द",
        "आँखों में दर्द",

        "కంటి నొప్పి",
        "కంటిలో నొప్పి",
        "కళ్లలో నొప్పి",
        "కళ్ళలో నొప్పి",
        "కంటి నొప్పిగా ఉంది",
    ],

    # -----------------------------------------------------
    # BURNING URINATION
    # -----------------------------------------------------

    "Burning Urination": [
        "burning urination",
        "burning while urinating",
        "pain while urinating",
        "burning urine",
        "painful urination",

        "पेशाब करते समय जलन",
        "पेशाब में जलन",
        "पेशाब करते समय दर्द",
        "पेशाब में दर्द",

        "మూత్రం పోసేటప్పుడు మంట",
        "మూత్ర విసర్జనలో మంట",
        "మూత్రం పోసేటప్పుడు నొప్పి",
        "మూత్రంలో మంట",
        "మూత్రం పోసేటప్పుడు మంటగా ఉంది",
    ],

    # -----------------------------------------------------
    # FREQUENT URINATION
    # -----------------------------------------------------

    "Frequent Urination": [
        "frequent urination",
        "urinating frequently",
        "frequent pee",
        "pee frequently",
        "urinate frequently",

        "बार बार पेशाब",
        "बार-बार पेशाब",
        "बार बार पेशाब आना",
        "बार बार पेशाब आता है",
        "बार बार पेशाब करना",

        "తరచుగా మూత్రం",
        "తరచుగా మూత్ర విసర్జన",
        "తరచుగా మూత్రం వస్తోంది",
        "తరచుగా మూత్రం వస్తుంది",
        "చాలా సార్లు మూత్రం",
    ],

    # -----------------------------------------------------
    # ABDOMINAL PAIN
    # -----------------------------------------------------

    "Abdominal Pain": [
        "abdominal pain",
        "abdomen pain",
        "pain in abdomen",
        "lower abdominal pain",

        "पेट में दर्द",
        "उदर दर्द",
        "पेट के नीचे दर्द",

        "కడుపులో నొప్పి",
        "ఉదర నొప్పి",
        "కడుపు కింద నొప్పి",
        "ఉదరంలో నొప్పి",
    ],

    # -----------------------------------------------------
    # HEARTBURN
    # -----------------------------------------------------

    "Heartburn": [
        "heartburn",
        "acid reflux",
        "acidity",
        "burning in chest",
        "acid",

        "सीने में जलन",
        "एसिडिटी",
        "पेट में एसिडिटी",
        "सीने में जलन है",

        "అసిడిటీ",
        "గుండెల్లో మంట",
        "గుండెలో మంట",
        "ఛాతీలో మంట",
        "చాతీలో మంట",
        "ఆమ్లత్వం",
    ],
}


# =========================================================
# LOCALIZED SYMPTOM NAMES
# =========================================================

SYMPTOM_NAMES = {

    "Fever": {
        "en": "Fever",
        "hi": "बुखार",
        "te": "జ్వరం",
    },

    "Cough": {
        "en": "Cough",
        "hi": "खांसी",
        "te": "దగ్గు",
    },

    "Headache": {
        "en": "Headache",
        "hi": "सिरदर्द",
        "te": "తలనొప్పి",
    },

    "Fatigue": {
        "en": "Fatigue",
        "hi": "थकान",
        "te": "అలసట",
    },

    "Body Pain": {
        "en": "Body Pain",
        "hi": "शरीर में दर्द",
        "te": "ఒంటి నొప్పులు",
    },

    "Sore Throat": {
        "en": "Sore Throat",
        "hi": "गले में दर्द",
        "te": "గొంతు నొప్పి",
    },

    "Runny Nose": {
        "en": "Runny Nose",
        "hi": "नाक बहना",
        "te": "ముక్కు కారడం",
    },

    "Sneezing": {
        "en": "Sneezing",
        "hi": "छींक",
        "te": "తుమ్ములు",
    },

    "Nausea": {
        "en": "Nausea",
        "hi": "मतली",
        "te": "వికారం",
    },

    "Vomiting": {
        "en": "Vomiting",
        "hi": "उल्टी",
        "te": "వాంతులు",
    },

    "Stomach Pain": {
        "en": "Stomach Pain",
        "hi": "पेट दर्द",
        "te": "కడుపు నొప్పి",
    },

    "Diarrhea": {
        "en": "Diarrhea",
        "hi": "दस्त",
        "te": "విరేచనాలు",
    },

    "Chills": {
        "en": "Chills",
        "hi": "ठंड लगना",
        "te": "చలి / వణుకు",
    },

    "Dizziness": {
        "en": "Dizziness",
        "hi": "चक्कर",
        "te": "తల తిరగడం",
    },

    "Loss of Appetite": {
        "en": "Loss of Appetite",
        "hi": "भूख कम लगना",
        "te": "ఆకలి లేకపోవడం",
    },

    "Chest Pain": {
        "en": "Chest Pain",
        "hi": "सीने में दर्द",
        "te": "చాతి నొప్పి",
    },

    "Shortness of Breath": {
        "en": "Shortness of Breath",
        "hi": "सांस लेने में कठिनाई",
        "te": "శ్వాస తీసుకోవడంలో ఇబ్బంది",
    },

    "Joint Pain": {
        "en": "Joint Pain",
        "hi": "जोड़ों में दर्द",
        "te": "కీళ్ల నొప్పి",
    },

    "Back Pain": {
        "en": "Back Pain",
        "hi": "कमर/पीठ दर्द",
        "te": "వెన్ను నొప్పి",
    },

    "Skin Rash": {
        "en": "Skin Rash",
        "hi": "त्वचा पर दाने",
        "te": "చర్మంపై దద్దుర్లు",
    },

    "Eye Pain": {
        "en": "Eye Pain",
        "hi": "आंखों में दर्द",
        "te": "కంటి నొప్పి",
    },

    "Burning Urination": {
        "en": "Burning Urination",
        "hi": "पेशाब में जलन",
        "te": "మూత్రంలో మంట",
    },

    "Frequent Urination": {
        "en": "Frequent Urination",
        "hi": "बार-बार पेशाब आना",
        "te": "తరచుగా మూత్రం రావడం",
    },

    "Abdominal Pain": {
        "en": "Abdominal Pain",
        "hi": "पेट में दर्द",
        "te": "కడుపులో నొప్పి",
    },

    "Heartburn": {
        "en": "Heartburn",
        "hi": "सीने में जलन",
        "te": "గుండెల్లో మంట",
    },
}


# =========================================================
# DISEASE NAME LOCALIZATION
# =========================================================

DISEASE_NAMES = {

    "Tonsillitis": {
        "en": "Tonsillitis",
        "hi": "टॉन्सिलाइटिस",
        "te": "టాన్సిలైటిస్",
    },

    "Common Cold": {
        "en": "Common Cold",
        "hi": "सामान्य सर्दी",
        "te": "సాధారణ జలుబు",
    },

    "Flu": {
        "en": "Flu",
        "hi": "फ्लू",
        "te": "ఫ్లూ",
    },

    "Migraine": {
        "en": "Migraine",
        "hi": "माइग्रेन",
        "te": "మైగ్రేన్",
    },

    "Gastritis": {
        "en": "Gastritis",
        "hi": "गैस्ट्राइटिस",
        "te": "గ్యాస్ట్రైటిస్",
    },

    "Food Poisoning": {
        "en": "Food Poisoning",
        "hi": "फूड पॉइजनिंग",
        "te": "ఫుడ్ పాయిజనింగ్",
    },

    "Urinary Tract Infection": {
        "en": "Urinary Tract Infection",
        "hi": "मूत्र मार्ग संक्रमण",
        "te": "మూత్ర మార్గ ఇన్ఫెక్షన్",
    },
}


# =========================================================
# EXTRACT SYMPTOMS
# =========================================================

def extract_symptoms(message):

    message_lower = message.lower()

    found_symptoms = []

    for symptom, keywords in SYMPTOM_KEYWORDS.items():

        for keyword in keywords:

            keyword_lower = keyword.lower().strip()

            if keyword_lower in message_lower:

                if symptom not in found_symptoms:
                    found_symptoms.append(symptom)

                break

    return found_symptoms


# =========================================================
# DETECT LANGUAGE
# =========================================================

def detect_language(message):

    # Telugu Unicode range
    if any("\u0C00" <= char <= "\u0C7F" for char in message):
        return "te"

    # Hindi Unicode range
    if any("\u0900" <= char <= "\u097F" for char in message):
        return "hi"

    return "en"


# =========================================================
# GET LOCALIZED SYMPTOM NAME
# =========================================================

def get_symptom_name(symptom, language):

    return SYMPTOM_NAMES.get(
        symptom,
        {}
    ).get(
        language,
        symptom
    )


# =========================================================
# GET LOCALIZED DISEASE NAME
# =========================================================

def get_disease_name(disease, language):

    return DISEASE_NAMES.get(
        disease,
        {}
    ).get(
        language,
        disease
    )


# =========================================================
# ASSESSMENT RESPONSE
# =========================================================

def build_assessment_response(disease, risk, language):

    localized_disease = get_disease_name(
        disease,
        language
    )

    if language == "hi":

        return (
            f"आपके बताए गए लक्षणों के आधार पर संभावित स्थिति: "
            f"{localized_disease}। "
            f"जोखिम स्तर: {risk}। "
            "यह केवल एक सामान्य स्वास्थ्य आकलन है और चिकित्सा निदान नहीं है। "
            "सही चिकित्सा सलाह के लिए योग्य स्वास्थ्य पेशेवर से परामर्श करें।"
        )

    if language == "te":

        return (
            f"మీరు తెలిపిన లక్షణాల ఆధారంగా సంభావ్య పరిస్థితి: "
            f"{localized_disease}. "
            f"ప్రమాద స్థాయి: {risk}. "
            "ఇది సాధారణ ఆరోగ్య అంచనా మాత్రమే, వైద్య నిర్ధారణ కాదు. "
            "సరైన వైద్య సలహా కోసం అర్హత కలిగిన ఆరోగ్య నిపుణుడిని సంప్రదించండి."
        )

    return (
        f"Based on the symptoms you mentioned, "
        f"the possible condition is: {localized_disease}. "
        f"Risk level: {risk}. "
        "This is only a general health assessment "
        "and not a medical diagnosis. "
        "Please consult a qualified healthcare professional "
        "for proper medical advice."
    )


# =========================================================
# SINGLE SYMPTOM RESPONSE
# =========================================================

def single_symptom_response(symptom, language):

    localized_symptom = get_symptom_name(
        symptom,
        language
    )

    if language == "hi":

        return (
            f"आपने {localized_symptom} का लक्षण बताया है। "
            "केवल एक लक्षण के आधार पर किसी संभावित बीमारी का "
            "विश्वसनीय अनुमान लगाना उचित नहीं है। "
            "कृपया अपने अन्य लक्षण भी बताएं ताकि बेहतर सामान्य "
            "स्वास्थ्य आकलन किया जा सके। "
            "यह चिकित्सा निदान नहीं है।"
        )

    if language == "te":

        return (
            f"మీరు {localized_symptom} అనే లక్షణాన్ని తెలిపారు. "
            "ఒక్క లక్షణం ఆధారంగా సంభావ్య వ్యాధిని నమ్మకంగా "
            "అంచనా వేయడం సరైనది కాదు. "
            "మెరుగైన సాధారణ ఆరోగ్య అంచనా కోసం మీకు ఉన్న ఇతర "
            "లక్షణాలను కూడా వివరించండి. "
            "ఇది వైద్య నిర్ధారణ కాదు."
        )

    return (
        f"You reported {localized_symptom}. "
        "A possible condition should not be predicted from "
        "a single symptom alone. "
        "Please describe your other symptoms for a better "
        "general health assessment. "
        "This is not a medical diagnosis."
    )


# =========================================================
# INSUFFICIENT INFORMATION RESPONSE
# =========================================================

def insufficient_response(language):

    if language == "hi":

        return (
            "आपके द्वारा दी गई जानकारी के आधार पर स्वास्थ्य आकलन "
            "करने के लिए पर्याप्त लक्षण नहीं हैं। कृपया अपने "
            "अन्य लक्षणों के बारे में बताएं।"
        )

    if language == "te":

        return (
            "మీరు ఇచ్చిన సమాచారంతో ఆరోగ్య అంచనా చేయడానికి "
            "తగినంత లక్షణాల సమాచారం లేదు. "
            "దయచేసి మీకు ఉన్న ఇతర లక్షణాలను వివరించండి."
        )

    return (
        "There is not enough symptom information to provide "
        "a meaningful health assessment. Please describe "
        "your other symptoms."
    )


# =========================================================
# EMERGENCY / HIGH-RISK RESPONSE
# =========================================================

def safety_response(symptom, language):

    localized_symptom = get_symptom_name(
        symptom,
        language
    )

    if language == "hi":

        return (
            f"आपने {localized_symptom} बताया है। "
            "यदि यह लक्षण गंभीर है, अचानक शुरू हुआ है या तेजी से बढ़ रहा है, "
            "तो तुरंत चिकित्सा सहायता लें। "
            "सीने में दर्द या सांस लेने में गंभीर कठिनाई जैसी स्थिति में "
            "आपातकालीन चिकित्सा सेवा से संपर्क करें। "
            "MedAssist AI केवल सामान्य स्वास्थ्य जानकारी प्रदान करता है।"
        )

    if language == "te":

        return (
            f"మీరు {localized_symptom} గురించి తెలిపారు. "
            "ఈ లక్షణం తీవ్రమైనదిగా ఉంటే, అకస్మాత్తుగా ప్రారంభమైతే లేదా "
            "త్వరగా పెరుగుతుంటే వెంటనే వైద్య సహాయం పొందండి. "
            "ఛాతీ నొప్పి లేదా తీవ్రమైన శ్వాస సమస్య ఉంటే అత్యవసర "
            "వైద్య సేవలను సంప్రదించండి. "
            "MedAssist AI సాధారణ ఆరోగ్య సమాచారాన్ని మాత్రమే అందిస్తుంది."
        )

    return (
        f"You reported {localized_symptom}. "
        "If this symptom is severe, sudden, or getting worse, "
        "seek medical attention promptly. "
        "For chest pain or severe breathing difficulty, "
        "contact emergency medical services. "
        "MedAssist AI provides general health information only."
    )


# =========================================================
# GENERAL HEALTH RESPONSES
# =========================================================

def general_response(message, language):

    message_lower = message.lower()

    # -----------------------------------------------------
    # DIET
    # -----------------------------------------------------

    diet_keywords = [
        "diet",
        "healthy diet",
        "food",
        "nutrition",

        "आहार",
        "खाना",
        "पोषण",

        "ఆహారం",
        "డైట్",
        "పోషకాహారం",
    ]

    if any(keyword in message_lower for keyword in diet_keywords):

        if language == "hi":

            return (
                "संतुलित आहार में फल, सब्जियां, साबुत अनाज, "
                "प्रोटीन और पर्याप्त मात्रा में तरल पदार्थ शामिल होते हैं। "
                "अपनी व्यक्तिगत आवश्यकताओं के अनुसार आहार चुनें।"
            )

        if language == "te":

            return (
                "సమతుల్య ఆహారంలో పండ్లు, కూరగాయలు, సంపూర్ణ ధాన్యాలు, "
                "ప్రోటీన్ మరియు తగినంత ద్రవాలు ఉండాలి. "
                "మీ వ్యక్తిగత అవసరాలకు అనుగుణంగా ఆహారాన్ని ఎంచుకోండి."
            )

        return (
            "A balanced diet generally includes fruits, vegetables, "
            "whole grains, protein sources, and sufficient fluids. "
            "Choose foods according to your individual needs."
        )

    # -----------------------------------------------------
    # EXERCISE
    # -----------------------------------------------------

    exercise_keywords = [
        "exercise",
        "workout",
        "physical activity",

        "व्यायाम",
        "कसरत",
        "शारीरिक गतिविधि",

        "వ్యాయామం",
        "శారీరక వ్యాయామం",
    ]

    if any(keyword in message_lower for keyword in exercise_keywords):

        if language == "hi":

            return (
                "नियमित शारीरिक गतिविधि समग्र स्वास्थ्य के लिए उपयोगी हो सकती है। "
                "अपनी फिटनेस और स्वास्थ्य स्थिति के अनुसार गतिविधियां चुनें।"
            )

        if language == "te":

            return (
                "నియమిత శారీరక వ్యాయామం మొత్తం ఆరోగ్యానికి సహాయపడుతుంది. "
                "మీ ఫిట్‌నెస్ మరియు ఆరోగ్య పరిస్థితికి అనుగుణమైన "
                "వ్యాయామాలను ఎంచుకోండి."
            )

        return (
            "Regular physical activity can support overall health. "
            "Choose activities appropriate for your fitness level "
            "and health condition."
        )

    # -----------------------------------------------------
    # HYDRATION
    # -----------------------------------------------------

    hydration_keywords = [
        "hydration",
        "water",
        "drink water",
        "dehydration",

        "पानी",
        "पानी पीना",
        "निर्जलीकरण",
        "जलयोजन",

        "నీరు",
        "నీళ్లు",
        "నీరు తాగడం",
        "డీహైడ్రేషన్",
    ]

    if any(keyword in message_lower for keyword in hydration_keywords):

        if language == "hi":

            return (
                "पर्याप्त पानी पीना शरीर के सामान्य कार्यों के लिए महत्वपूर्ण है। "
                "दिनभर पर्याप्त तरल पदार्थ लेते रहें। "
                "अत्यधिक प्यास, बहुत कम पेशाब या गंभीर कमजोरी जैसे "
                "लक्षण होने पर चिकित्सा सलाह लें।"
            )

        if language == "te":

            return (
                "తగినంత నీరు తాగడం శరీర సాధారణ కార్యకలాపాలకు ముఖ్యమైనది. "
                "రోజంతా తగినంత ద్రవాలు తీసుకోండి. "
                "తీవ్రమైన దాహం, చాలా తక్కువ మూత్రం లేదా తీవ్రమైన బలహీనత "
                "ఉంటే వైద్య సలహా పొందండి."
            )

        return (
            "Staying hydrated is important for normal body functions. "
            "Drink sufficient fluids throughout the day. "
            "If you have severe thirst, very little urination, "
            "or significant weakness, seek medical advice."
        )

    return None


# =========================================================
# MAIN CHATBOT
# =========================================================

def get_response(user_message):

    message = user_message.lower().strip()

    language = detect_language(user_message)

    # -----------------------------------------------------
    # EMPTY MESSAGE
    # -----------------------------------------------------

    if not message:

        if language == "hi":
            return "कृपया अपना संदेश या लक्षण बताएं।"

        if language == "te":
            return "దయచేసి మీ సందేశం లేదా లక్షణాలను వివరించండి."

        return "Please enter your message or describe your symptoms."

    # -----------------------------------------------------
    # GREETING
    # -----------------------------------------------------

    greeting_messages = [
        "hello",
        "hi",
        "hey",
        "hello there",

        "नमस्ते",
        "नमस्कार",
        "नमस्ते!",

        "హలో",
        "హాయ్",
        "నమస్కారం",
    ]

    if message in greeting_messages:

        if language == "hi":

            return (
                "नमस्ते! 👋 मैं MedAssist AI हूं। "
                "आप अपने लक्षणों के बारे में बता सकते हैं और "
                "मैं एक सामान्य स्वास्थ्य आकलन प्रदान कर सकता हूं।"
            )

        if language == "te":

            return (
                "నమస్కారం! 👋 నేను MedAssist AI. "
                "మీ లక్షణాల గురించి చెప్పండి. "
                "నేను సాధారణ ఆరోగ్య అంచనాను అందించగలను."
            )

        return (
            "Hello! 👋 I am MedAssist AI. "
            "You can tell me about your symptoms and "
            "I can provide a general health assessment."
        )

    # -----------------------------------------------------
    # EXTRACT SYMPTOMS
    # -----------------------------------------------------

    symptoms = extract_symptoms(user_message)

    print("========================================")
    print("USER MESSAGE:", user_message)
    print("DETECTED LANGUAGE:", language)
    print("DETECTED SYMPTOMS:", symptoms)
    print("========================================")

    # -----------------------------------------------------
    # HIGH-RISK SYMPTOMS
    # -----------------------------------------------------

    emergency_symptoms = [
        "Chest Pain",
        "Shortness of Breath",
    ]

    for symptom in emergency_symptoms:

        if symptom in symptoms:

            return safety_response(
                symptom,
                language
            )

    # -----------------------------------------------------
    # ONE SYMPTOM
    # -----------------------------------------------------

    if len(symptoms) == 1:

        return single_symptom_response(
            symptoms[0],
            language
        )

    # -----------------------------------------------------
    # MULTIPLE SYMPTOMS
    # -----------------------------------------------------

    if len(symptoms) >= 2:

        try:

            result = analyze_symptoms(symptoms)
            disease, risk = result[0], result[1]

            print("ML PREDICTION:", disease)
            print("ML RISK:", risk)

            return build_assessment_response(
                disease,
                risk,
                language
            )

        except Exception as e:

            print("SYMPTOM ANALYSIS ERROR:", e)

            return insufficient_response(language)

    # -----------------------------------------------------
    # GENERAL HEALTH INFORMATION
    # -----------------------------------------------------

    response = general_response(
        message,
        language
    )

    if response:
        return response

    # -----------------------------------------------------
    # DEFAULT RESPONSE
    # -----------------------------------------------------

    if language == "hi":

        return (
            "मैं सामान्य स्वास्थ्य जानकारी और लक्षणों के आकलन में "
            "मदद कर सकता हूं। आप बुखार, खांसी, सिरदर्द, मतली, "
            "उल्टी, पेट दर्द, थकान, शरीर में दर्द, गले में दर्द, "
            "चक्कर, दस्त, सीने में दर्द या सांस लेने में कठिनाई "
            "जैसे लक्षणों के बारे में बता सकते हैं।"
        )

    if language == "te":

        return (
            "నేను సాధారణ ఆరోగ్య సమాచారం మరియు లక్షణాల అంచనాలో "
            "సహాయం చేయగలను. జ్వరం, దగ్గు, తలనొప్పి, వికారం, "
            "వాంతులు, కడుపు నొప్పి, అలసట, ఒంటి నొప్పులు, "
            "గొంతు నొప్పి, తల తిరగడం, విరేచనాలు, ఛాతి నొప్పి "
            "లేదా శ్వాస తీసుకోవడంలో ఇబ్బంది వంటి లక్షణాల గురించి "
            "చెప్పవచ్చు."
        )

    return (
        "I can help with general health information and symptom "
        "assessment. You can tell me about symptoms such as "
        "fever, cough, headache, nausea, vomiting, stomach pain, "
        "fatigue, body pain, sore throat, dizziness, diarrhea, "
        "chest pain, breathing difficulty, joint pain, back pain, "
        "skin rash, weakness, or dehydration."
    )