import streamlit as st
from document_loader import load_document
from ddr_generator import generate_ddr

st.title("AI DDR Report Generator")

inspection = st.file_uploader("Upload Inspection Report")

thermal = st.file_uploader("Upload Thermal Report")

if inspection and thermal:

    inspection_text = inspection.read().decode()

    thermal_text = thermal.read().decode()

    if st.button("Generate Report"):

        report = generate_ddr(inspection_text, thermal_text)

        st.text_area("DDR Report", report, height=500)
