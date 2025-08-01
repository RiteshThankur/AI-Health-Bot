from fpdf import FPDF
from datetime import datetime

def generate_medical_report(name, age, symptoms, diagnosis, diet, precautions):
    filename = f"report_{name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)

    # Title
    pdf.cell(0, 10, "AI Medical Bot - Diagnosis Report", ln=True, align='C')
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}", ln=True, align='R')
    pdf.ln(10)

    # Patient Info
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Patient Details:", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, f"Name: {name}", ln=True)
    pdf.cell(0, 10, f"Age: {age}", ln=True)
    pdf.ln(5)

    # Symptoms
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Symptoms:", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, symptoms)
    pdf.ln(5)

    # Diagnosis
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Predicted Disease:", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, diagnosis, ln=True)
    pdf.ln(5)

    # Diet
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Suggested Diet:", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, diet)
    pdf.ln(5)

    # Precautions
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Precautions:", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, precautions)
    pdf.ln(10)

    pdf.output(f"static/{filename}")
    return filename
