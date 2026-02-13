from document_loader import load_document
from extractor import extract_structured_data
from severity_engine import calculate_severity
from report_generator import generate_final_report
from validator import find_missing_information

inspection = load_document("sample_data/inspection_report.txt")
thermal = load_document("sample_data/thermal_report.txt")

structured = extract_structured_data(inspection, thermal)

severity, severity_reason = calculate_severity(structured)

missing_info = find_missing_information()

report = generate_final_report(
    structured,
    severity,
    severity_reason,
    missing_info
)

with open("output/final_ddr_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("Final professional DDR generated")
