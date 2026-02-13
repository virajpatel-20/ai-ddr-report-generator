def calculate_severity(structured_data):

    text = structured_data.lower()

    if "structural collapse" in text or "severe structural damage confirmed" in text:
        return "HIGH", "Confirmed structural damage explicitly present."

    elif "thermal anomaly" in text or "moisture" in text:
        return "MODERATE", "Moisture intrusion detected with no confirmed structural damage."

    else:
        return "LOW", "Only cosmetic or minor issues detected."
