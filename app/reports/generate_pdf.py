from fpdf import FPDF

def create_pdf(data):
    pdf = FPDF()
    pdf.add_page()

    pdf.image("assets/logo.png", 10, 8, 30)
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "PC Diagnostic Report", ln=True)

    pdf.set_font("Arial", size=12)
    for k, v in data.items():
        pdf.cell(0, 8, f"{k}: {v}", ln=True)

    pdf.image("assets/signature.png", 150, 250, 40)
    pdf.output("report.pdf")
