from fpdf import FPDF
import datetime

class StatsPDFReport(FPDF):
    def header(self):
        self.set_fill_color(128, 0, 32)
        self.rect(0, 0, 210, 24, 'F')
        self.set_font("Helvetica", "B", 15)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, "StatPro MCA - Quantitative Statistical Report", ln=True, align="C")
        self.set_font("Helvetica", "", 9)
        self.set_text_color(245, 222, 179)
        self.cell(0, 6, f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="C")
        self.ln(8)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"MCA Data Science Lab | Page {self.page_no()}", align="C")

def generate_summary_pdf(title, metrics_dict, steps_dict=None):
    pdf = StatsPDFReport()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(128, 0, 32)
    pdf.cell(0, 10, f"Module: {title}", ln=True)
    pdf.ln(2)
    
    # Metrics Table
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(235, 235, 235)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(95, 8, "Statistical Parameter", border=1, fill=True)
    pdf.cell(95, 8, "Computed Value", border=1, fill=True, ln=True)
    
    pdf.set_font("Helvetica", "", 10)
    for k, v in metrics_dict.items():
        pdf.cell(95, 8, str(k), border=1)
        val_str = f"{v:.4f}" if isinstance(v, float) else str(v)
        pdf.cell(95, 8, val_str, border=1, ln=True)
        
    if steps_dict:
        pdf.ln(8)
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(128, 0, 32)
        pdf.cell(0, 8, "Formula & Step-by-Step Substitution:", ln=True)
        pdf.set_font("Courier", "", 9)
        pdf.set_text_color(30, 30, 30)
        for label, eq in steps_dict.items():
            clean_eq = eq.encode("latin-1", "replace").decode("latin-1")
            pdf.multi_cell(0, 6, f"[{label}] {clean_eq}")
            pdf.ln(1)
            
    return bytes(pdf.output())
