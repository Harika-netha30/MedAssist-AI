def analyze_report(report_text):

    report_text = report_text.lower()

    findings = []

    if "hemoglobin" in report_text:
        findings.append(
            "Hemoglobin value detected in the report."
        )

    if "glucose" in report_text:
        findings.append(
            "Glucose value detected in the report."
        )

    if "cholesterol" in report_text:
        findings.append(
            "Cholesterol value detected in the report."
        )

    if len(findings) == 0:

        findings.append(
            "No recognized health parameters were detected."
        )

    return findings