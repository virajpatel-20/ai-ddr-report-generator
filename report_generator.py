import ollama
from datetime import datetime


def generate_final_report(structured_data, severity, severity_reason, missing_info):

    # Format missing info
    missing_text = "\n".join([f"• {item}" for item in missing_info])

    # Confidence score logic
    confidence_score = 90 - (len(missing_info) * 2)
    confidence_score = max(confidence_score, 80)

    timestamp = datetime.now().strftime("%d %B %Y, %H:%M")

    # IMPORTANT: We explicitly forbid severity generation
    prompt = f"""
You are a structural diagnostic engineer.

CRITICAL INSTRUCTIONS:

DO NOT generate severity assessment.
DO NOT mention severity level.
DO NOT evaluate severity.
DO NOT mention structural integrity risk.

Generate DDR report with these sections ONLY:

Property Issue Summary
Area-wise Observations
Probable Root Cause
Recommended Actions
Additional Notes
Missing or Unclear Information

Use only this structured data:

{structured_data}

Missing Information:
{missing_text}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.1}
    )

    ai_content = response["message"]["content"]

    # Now we manually construct full report with LOCKED severity
    final_report = f"""
============================================================
DETAILED DIAGNOSTIC REPORT (DDR)
============================================================

Report Generated On: {timestamp}

Diagnostic Confidence Score: {confidence_score}%

------------------------------------------------------------
{ai_content.strip()}

------------------------------------------------------------
Severity Assessment
------------------------------------------------------------

Severity Level: {severity}

Reasoning:
{severity_reason}

------------------------------------------------------------
Missing or Unclear Information
------------------------------------------------------------

{missing_text}

============================================================
END OF REPORT
============================================================
"""

    return final_report.strip()
