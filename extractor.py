import ollama

def extract_structured_data(inspection_text, thermal_text):

    prompt = f"""
Extract structured information from reports.

Return STRICT JSON format:

{{
    "areas": [
        {{
            "area": "",
            "inspection_findings": "",
            "thermal_findings": "",
            "issue_detected": true/false
        }}
    ],
    "missing_information": [],
    "conflicts": []
}}

Inspection Report:
{inspection_text}

Thermal Report:
{thermal_text}
"""

    response = ollama.chat(
        model='llama3.2',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']
