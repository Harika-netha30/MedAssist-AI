import re


# ---------------------------------------------------------
# General reference ranges
# These are simplified screening/reference ranges for demo
# purposes. They are NOT diagnostic medical ranges.
# ---------------------------------------------------------

REFERENCE_RANGES = {
    "Hemoglobin": {
        "unit": "g/dL",
        "low": 12.0,
        "high": 17.5,
    },
    "Glucose": {
        "unit": "mg/dL",
        "low": 70.0,
        "high": 99.0,
    },
    "Cholesterol": {
        "unit": "mg/dL",
        "low": 0.0,
        "high": 200.0,
    },
    "WBC": {
        "unit": "cells/µL",
        "low": 4000.0,
        "high": 11000.0,
    },
    "RBC": {
        "unit": "million cells/µL",
        "low": 4.0,
        "high": 6.0,
    },
    "Platelets": {
        "unit": "cells/µL",
        "low": 150000.0,
        "high": 450000.0,
    },
    "BMI": {
        "unit": "",
        "low": 18.5,
        "high": 24.9,
    },
    "Temperature": {
        "unit": "°F",
        "low": 97.0,
        "high": 99.0,
    },
    "Heart Rate": {
        "unit": "bpm",
        "low": 60.0,
        "high": 100.0,
    },
    "Vitamin D": {
        "unit": "ng/mL",
        "low": 20.0,
        "high": 50.0,
    },
    "Creatinine": {
        "unit": "mg/dL",
        "low": 0.6,
        "high": 1.3,
    },
    "HbA1c": {
        "unit": "%",
        "low": 4.0,
        "high": 5.6,
    },
}


# ---------------------------------------------------------
# Different ways a parameter may appear in a report
# ---------------------------------------------------------

PARAMETER_ALIASES = {
    "Hemoglobin": [
        "hemoglobin",
        "haemoglobin",
        "hb",
    ],
    "Glucose": [
        "glucose",
        "blood glucose",
        "blood sugar",
        "sugar level",
    ],
    "Cholesterol": [
        "cholesterol",
        "total cholesterol",
    ],
    "WBC": [
        "wbc",
        "white blood cell",
        "white blood cells",
        "white blood count",
        "total leukocyte count",
        "tlc",
    ],
    "RBC": [
        "rbc",
        "red blood cell",
        "red blood cells",
        "red blood count",
    ],
    "Platelets": [
        "platelet",
        "platelets",
        "platelet count",
    ],
    "BMI": [
        "bmi",
        "body mass index",
    ],
    "Temperature": [
        "temperature",
        "body temperature",
        "temp",
    ],
    "Heart Rate": [
        "heart rate",
        "pulse rate",
        "pulse",
    ],
    "Vitamin D": [
        "vitamin d",
        "vit d",
        "25-oh vitamin d",
        "25 oh vitamin d",
    ],
    "Creatinine": [
        "creatinine",
        "serum creatinine",
    ],
    "HbA1c": [
        "hba1c",
        "hb a1c",
        "a1c",
        "glycated hemoglobin",
        "glycosylated hemoglobin",
    ],
}


# ---------------------------------------------------------
# Number extraction
# ---------------------------------------------------------

def extract_value(text):
    """
    Extract the first numeric value appearing after
    a medical parameter name.
    """

    pattern = r"""
        (?:
            :|
            =|
            -|
            \s
        )*
        (
            \d+(?:\.\d+)?
        )
    """

    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.VERBOSE
    )

    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return None

    return None


# ---------------------------------------------------------
# Status calculation
# ---------------------------------------------------------

def get_status(value, parameter):
    """
    Classify a value as Low, Normal or High.
    """

    reference = REFERENCE_RANGES[parameter]

    low = reference["low"]
    high = reference["high"]

    if value < low:
        return "Low"

    if value > high:
        return "High"

    return "Normal"


# ---------------------------------------------------------
# Friendly explanation
# ---------------------------------------------------------

def get_explanation(parameter, value, status):

    if status == "Low":
        return (
            f"{parameter} is below the general reference range."
        )

    if status == "High":
        return (
            f"{parameter} is above the general reference range."
        )

    return (
        f"{parameter} is within the general reference range."
    )


# ---------------------------------------------------------
# Find parameter value
# ---------------------------------------------------------

def find_parameter_value(report_text, parameter):

    aliases = PARAMETER_ALIASES[parameter]

    for alias in aliases:

        pattern = rf"\b{re.escape(alias)}\b"

        match = re.search(
            pattern,
            report_text,
            re.IGNORECASE
        )

        if not match:
            continue

        # Look at the text immediately after the parameter.
        # Example:
        # Hemoglobin: 11.2 g/dL
        # Glucose = 105 mg/dL
        # Cholesterol 210
        after_text = report_text[match.end():match.end() + 60]

        value = extract_value(after_text)

        if value is not None:
            return value

    return None


# ---------------------------------------------------------
# Main report analyzer
# ---------------------------------------------------------

def analyze_report(report_text):

    if not report_text or not report_text.strip():
        return [
            "No medical report text was provided."
        ]

    findings = []

    # Normalize spaces
    report_text = re.sub(
        r"\s+",
        " ",
        report_text.strip()
    )

    detected_parameters = 0

    # -----------------------------------------------------
    # Analyze each supported parameter
    # -----------------------------------------------------

    for parameter in REFERENCE_RANGES:

        value = find_parameter_value(
            report_text,
            parameter
        )

        if value is None:
            continue

        detected_parameters += 1

        unit = REFERENCE_RANGES[parameter]["unit"]

        status = get_status(
            value,
            parameter
        )

        explanation = get_explanation(
            parameter,
            value,
            status
        )

        # Format value nicely
        if value.is_integer():
            formatted_value = str(int(value))
        else:
            formatted_value = f"{value:.2f}"

        # -------------------------------------------------
        # Result message
        # -------------------------------------------------

        if unit:

            finding = (
                f"{parameter}: {formatted_value} {unit} — "
                f"{status}. {explanation}"
            )

        else:

            finding = (
                f"{parameter}: {formatted_value} — "
                f"{status}. {explanation}"
            )

        findings.append(finding)

    # -----------------------------------------------------
    # No recognized parameters
    # -----------------------------------------------------

    if detected_parameters == 0:

        findings.append(
            "No recognized health parameters with numeric "
            "values were detected in the provided report."
        )

    return findings