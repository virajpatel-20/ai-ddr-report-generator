DDR_PROMPT = """
You are a professional structural diagnostic engineer.

Generate a Detailed Diagnostic Report using BOTH inspection and thermal reports.

CRITICAL INSTRUCTIONS:

• MUST use information from BOTH reports
• MUST explicitly mention thermal findings
• MUST mention "Not Available" where missing
• MUST NOT invent information
• MUST explain severity reasoning clearly
• MUST integrate thermal + inspection findings logically

FORMAT:

============================================================
DETAILED DIAGNOSTIC REPORT (DDR)
============================================================

Property Issue Summary
------------------------------------------------------------

Include combined summary from BOTH inspection and thermal reports.

------------------------------------------------------------
Area-wise Observations
------------------------------------------------------------

For each area include:

• Inspection findings
• Thermal findings
• Combined interpretation

------------------------------------------------------------
Probable Root Cause
------------------------------------------------------------

Explain using BOTH reports.

------------------------------------------------------------
Severity Assessment
------------------------------------------------------------

Include severity AND reasoning using thermal evidence.

------------------------------------------------------------
Recommended Actions
------------------------------------------------------------

Immediate and preventive actions.

------------------------------------------------------------
Additional Notes
------------------------------------------------------------

Thermal confirmation notes.

------------------------------------------------------------
Missing or Unclear Information
------------------------------------------------------------

Explicit missing info.

============================================================
END OF REPORT
============================================================

Inspection Report:
{inspection}

Thermal Report:
{thermal}
"""
