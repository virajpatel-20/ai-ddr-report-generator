def calculate_confidence(structured_data):

    score = 100

    if "Not Available" in structured_data:
        score -= 10

    if "conflict" in structured_data.lower():
        score -= 15

    return f"{score}% confidence in diagnosis"
