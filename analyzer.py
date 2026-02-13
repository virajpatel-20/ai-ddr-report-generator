import ollama

def analyze_issues(structured_data):

    prompt = f"""
You are a senior structural diagnostic engineer.

Analyze the structured data and determine severity STRICTLY based on evidence.

Severity Rules:

LOW:
- Cosmetic issues only
- No thermal anomaly

MODERATE:
- Moisture present
- Thermal anomaly present
- No structural damage confirmed

HIGH:
- Structural damage explicitly confirmed
- Structural failure risk clearly stated

CRITICAL RULE:
If structural damage is NOT explicitly confirmed → DO NOT assign HIGH severity.

Return in this format:

Severity Level: [LOW / MODERATE / HIGH]

Reasoning:
[clear evidence-based reasoning]

Data:
{structured_data}
"""

    response = ollama.chat(
        model='llama3.2',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']
