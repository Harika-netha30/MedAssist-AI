
import re
import unicodedata


# -----------------------------------------
# MEDICAL PARAMETER CONFIGURATION
# -----------------------------------------

PARAMETERS = {
    "hemoglobin": {
        "names": [
            "hemoglobin", "haemoglobin", "hb",
            "हीमोग्लोबिन", "హీమోగ్లోబిన్"
        ],
        "unit": "g/dL",
        "range": (12.0, 17.5)
    },

    "glucose": {
        "names": [
            "glucose", "blood sugar", "blood glucose",
            "ग्लूकोज", "ब्लड शुगर",
            "గ్లూకోజ్", "రక్తంలో చక్కెర"
        ],
        "unit": "mg/dL",
        "range": (70, 99)
    },

    "cholesterol": {
        "names": [
            "cholesterol", "total cholesterol",
            "कोलेस्ट्रॉल", "కొలెస్ట్రాల్"
        ],
        "unit": "mg/dL",
        "range": (0, 199)
    },

    "rbc": {
        "names": [
            "rbc", "red blood cells",
            "लाल रक्त कोशिकाएं", "ఎర్ర రక్త కణాలు"
        ],
        "unit": "million/µL",
        "range": (4.0, 5.5)
    },

    "wbc": {
        "names": [
            "wbc", "white blood cells",
            "श्वेत रक्त कोशिकाएं", "తెల్ల రక్త కణాలు"
        ],
        "unit": "cells/µL",
        "range": (4000, 11000)
    },

    "platelets": {
        "names": [
            "platelets", "platelet count",
            "प्लेटलेट्स", "प्लेटलेट",
            "ప్లేట్‌లెట్స్", "ప్లేట్‌లెట్ కౌంట్"
        ],
        "unit": "cells/µL",
        "range": (150000, 450000)
    },

    "creatinine": {
        "names": [
            "creatinine", "क्रिएटिनिन",
            "క్రియాటినిన్"
        ],
        "unit": "mg/dL",
        "range": (0.6, 1.3)
    }
}


# -----------------------------------------
# LANGUAGE DETECTION
# -----------------------------------------

def detect_language(text):

    if re.search(r'[\u0C00-\u0C7F]', text):
        return "te"

    if re.search(r'[\u0900-\u097F]', text):
        return "hi"

    return "en"


# -----------------------------------------
# TRANSLATIONS
# -----------------------------------------

MESSAGES = {
    "en": {
        "low": "is below the configured reference range.",
        "high": "is above the configured reference range.",
        "normal": "is within the configured reference range.",
        "detected": "was detected, but its numerical value was not found.",
        "missing": "No recognized health parameters were detected.",
        "disclaimer": (
            "Reference-range comparison is informational only. "
            "Ranges may vary by age, sex, laboratory and clinical context. "
            "This analysis is not a medical diagnosis."
        )
    },

    "hi": {
        "low": "निर्धारित संदर्भ सीमा से कम है।",
        "high": "निर्धारित संदर्भ सीमा से अधिक है।",
        "normal": "निर्धारित संदर्भ सीमा के भीतर है।",
        "detected": "पहचाना गया, लेकिन संख्यात्मक मान नहीं मिला।",
        "missing": "कोई पहचाना गया स्वास्थ्य पैरामीटर नहीं मिला।",
        "disclaimer": (
            "यह जानकारी केवल सामान्य संदर्भ के लिए है। "
            "संदर्भ सीमाएँ व्यक्ति और प्रयोगशाला के अनुसार बदल सकती हैं। "
            "यह चिकित्सा निदान नहीं है।"
        )
    },

    "te": {
        "low": "నిర్దేశించిన సూచన పరిధి కంటే తక్కువగా ఉంది.",
        "high": "నిర్దేశించిన సూచన పరిధి కంటే ఎక్కువగా ఉంది.",
        "normal": "నిర్దేశించిన సూచన పరిధిలో ఉంది.",
        "detected": "గుర్తించబడింది, కానీ సంఖ్యా విలువ కనుగొనబడలేదు.",
        "missing": "గుర్తించబడిన ఆరోగ్య పారామీటర్లు ఏవీ లేవు.",
        "disclaimer": (
            "ఈ సమాచారం సాధారణ అవగాహన కోసం మాత్రమే. "
            "సూచన పరిధులు వ్యక్తి మరియు ప్రయోగశాల ఆధారంగా మారవచ్చు. "
            "ఇది వైద్య నిర్ధారణ కాదు."
        )
    }
}


# -----------------------------------------
# NORMALIZE TEXT
# -----------------------------------------

def normalize_text(text):

    text = unicodedata.normalize("NFKC", text)

    return text.strip()


# -----------------------------------------
# FIND PARAMETER
# -----------------------------------------

def find_parameter(text, names):

    for name in sorted(names, key=len, reverse=True):

        pattern = r"(?<!\w)" + re.escape(name) + r"(?!\w)"

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match

    return None


# -----------------------------------------
# EXTRACT NUMERICAL VALUE
# -----------------------------------------

def extract_value(text, position):

    remaining_text = text[position:]

    match = re.search(
        r"[:=\s-]*([+-]?\d+(?:\.\d+)?)\s*"
        r"(g/dL|mg/dL|mmol/L|cells/µL|cells/uL|"
        r"million/µL|million/uL|%|/µL)?",
        remaining_text,
        re.IGNORECASE
    )

    if match:
        return float(match.group(1)), match.group(2)

    return None, None


# -----------------------------------------
# ANALYZE MEDICAL REPORT
# -----------------------------------------

def analyze_report(report_text):

    report_text = normalize_text(report_text)

    language = detect_language(report_text)

    messages = MESSAGES[language]

    findings = []

    text = report_text.lower()

    for parameter, details in PARAMETERS.items():

        match = find_parameter(text, details["names"])

        if not match:
            continue

        value, unit = extract_value(
            text,
            match.end()
        )

        if value is None:

            findings.append(
                f"{parameter.capitalize()} {messages['detected']}"
            )

            continue

        low, high = details["range"]

        if value < low:
            status = messages["low"]

        elif value > high:
            status = messages["high"]

        else:
            status = messages["normal"]

        actual_unit = unit or details["unit"]

        findings.append(
            f"{parameter.capitalize()}: {value:g} "
            f"{actual_unit} - {status}"
        )

    if not findings:

        findings.append(messages["missing"])

    findings.append(messages["disclaimer"])

    return findings
