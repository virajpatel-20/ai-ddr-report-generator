# AI DDR Report Generator

## Automated Detailed Diagnostic Report Generation using AI

---

## Overview

The AI DDR Report Generator is a structured AI workflow system designed to automatically generate a Detailed Diagnostic Report (DDR) from inspection and thermal imaging reports.

This system reads raw inspection and thermal findings, extracts structured observations, analyzes moisture-related conditions, applies deterministic severity logic, and produces a professional client-ready diagnostic report.

The primary objective of this project is to demonstrate reliable AI workflow engineering, combining AI-driven extraction with deterministic validation and controlled report generation.

---

## Problem Statement

Inspection and thermal reports contain critical information about property conditions, but manually analyzing and converting these reports into structured diagnostic documents is time-consuming and prone to inconsistency.

This project automates that process using AI while ensuring reliability, explainability, and engineering-grade output quality.

---

## Solution Approach

The system follows a modular pipeline architecture designed for reliability and accuracy:

1. Document Loader  
   Loads inspection and thermal report data.

2. Structured Data Extractor  
   Uses a local language model to extract key observations and findings.

3. Validation Layer  
   Detects missing, incomplete, or unclear information.

4. Severity Engine (Deterministic Logic)  
   Assigns severity based on rule-based engineering logic instead of relying solely on AI.

5. Controlled Report Generator  
   Generates a professional DDR report using structured input and validation safeguards.

---

## System Architecture

Input Reports
↓
Document Loader
↓
Structured Data Extractor (LLM)
↓
Validation Layer
↓
Severity Engine (Deterministic Logic)
↓
Controlled Report Generator (LLM)
↓
Final Detailed Diagnostic Report


---

## Key Features

- Automated DDR report generation
- Structured observation extraction using AI
- Deterministic severity engine to prevent hallucinated severity
- Missing information detection and reporting
- Professional engineering-grade report formatting
- Diagnostic confidence scoring
- Offline operation using local LLM (Ollama – Llama 3.2)
- Reliable and explainable AI workflow

---

## Reliability and Engineering Safeguards

Unlike basic prompt-based AI systems, this project includes engineering safeguards to ensure reliability:

- Severity assessment is controlled by deterministic logic
- AI is prevented from assigning unsupported structural conclusions
- Missing information is explicitly identified and reported
- Structured pipeline ensures controlled and explainable output

This design improves system trustworthiness and prevents hallucinations.

---

## Tech Stack

- Python
- Ollama (Local LLM – Llama 3.2)
- Streamlit (Optional UI)
- ReportLab (PDF Export)
- Modular pipeline architecture

---

## Project Structure

ai-ddr-report-generator/
│
├── main.py
├── document_loader.py
├── extractor.py
├── severity_engine.py
├── validator.py
├── report_generator.py
├── pdf_exporter.py
├── streamlit_app.py
│
├── sample_data/
├── output/
│
├── requirements.txt
├── README.md


---

## How to Run the Project

### Step 1: Install Dependencies

---

### Step 2: Start Ollama Model

---

### Step 3: Run the System


The system will generate a structured DDR report in the output folder.

---

## Example Output Includes

- Property Issue Summary
- Area-wise Observations
- Probable Root Cause
- Severity Assessment (Deterministic)
- Recommended Actions
- Additional Notes
- Missing or Unclear Information
- Diagnostic Confidence Score

---

## Limitations

- Accuracy depends on quality of input inspection reports
- Currently optimized for text-based reports
- Does not replace professional structural engineering assessment

---

## Future Improvements

- Support PDF inspection and thermal report inputs
- Deploy as a web application
- Integrate database for multi-property report management
- Improve extraction accuracy using hybrid rule-based + AI approach

---

## Author

AI DDR Report Generator

Developed as part of Applied AI workflow engineering assignment.

This project demonstrates real-world AI system design, reliability engineering, and controlled AI workflow implementation.

---





Install dependencies:

