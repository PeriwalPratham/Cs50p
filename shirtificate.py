from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        # le titlee
        self.set_font("helvetica", style="B", size=40)
        
        self.cell(0, 40, "YOU can type anything on shirt", align="C")
        self.ln(20)
x = input("Name")
pdf = PDF()
pdf.add_page()
pdf.image("shirtificate.png", x=15, y=60, w=180)

# Addin my name!
pdf.set_font("helvetica", style="B", size=24)
pdf.set_text_color(255, 255, 255)  
pdf.set_xy(0, 120)
pdf.cell(0, 10,x, align="C")
# voila!
pdf.output("shirtificate.pdf")