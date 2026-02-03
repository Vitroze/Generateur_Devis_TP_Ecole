from fpdf import FPDF

def encode_utf8(text):
    return text.encode('utf-8').decode('latin-1')

TVA = 20  # TVA percentage
def generate_pdf(devis, filename):

    pdf = FPDF()
    pdf.add_page()
    pdf.add_font("Arial", "", "resource/fonts/arial.ttf", uni=True)
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt=f"Devis pour {devis['client']}", ln=True, align='C')
    pdf.cell(200, 10, txt=f"Société: {devis['company']}", ln=True)
    pdf.cell(200, 10, txt=f"Date: {devis['date']}", ln=True)
    pdf.ln(10)

    pdf.cell(100, 10, txt="Description", border=1)
    pdf.cell(30, 10, txt="Quantité", border=1)
    pdf.cell(30, 10, txt="Prix", border=1)
    pdf.cell(30, 10, txt="Total", border=1)
    pdf.ln()

    for item in devis['items']:
        total_price = item['price'] * item['quantity']
        pdf.cell(100, 10, txt=item['description'], border=1)
        pdf.cell(30, 10, txt=f"x{item['quantity']}", border=1)
        pdf.cell(30, 10, txt=f"{item['price']:.2f}", border=1)
        pdf.cell(30, 10, txt=f"{total_price:.2f}", border=1)
        pdf.ln()

    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Total : {devis['total']:.2f}", ln=True)
    pdf.cell(200, 10, txt=f"Total (TVA incluse) : {devis['total'] * (1 + TVA / 100):.2f}€", ln=True)
    pdf.cell(200, 10, txt=f"Pourcentage de TVA : {TVA}%", ln=True)

    pdf.output(f"pdf/{filename}")