import os
import json
import function.pdf as pdf
import function.alert as falert

def generate_devis(sCompagnyName, sClientName, sDate, lItems):
    total = sum(item['price'] * item['quantity'] for item in lItems)
    devis = {
        "company": sCompagnyName,
        "client": sClientName,
        "date": sDate,
        "items": lItems,
        "total": total
    }
    
    filename = f"devis_{sClientName.lower().replace(' ', '_')}_{sDate.lower().replace('/', '-')}.pdf"
    with open(f"json/{filename.replace('.pdf', '.json')}", "w", encoding="utf-8") as f:
        json.dump(devis, f, ensure_ascii=False, indent=4)

    pdf.generate_pdf(devis, filename)
    falert.alertBox("Devis Généré", f"Le devis a été généré avec succès : {filename}")


def load_devis(filename):
    with open(f"json/{filename}", "r", encoding="utf-8") as f:
        devis = json.load(f)
    return devis

def get_devis_list():
    files = os.listdir("json")
    devis_files = [f for f in files if f.endswith(".json")]
    return devis_files

def delete_devis(filename):
    json_path = f"json/{filename}"
    pdf_path = f"pdf/{filename.replace('.json', '.pdf')}"
    if os.path.exists(json_path):
        os.remove(json_path)
    if os.path.exists(pdf_path):
        os.remove(pdf_path)

    falert.alertBox("Devis Supprimé", f"Le devis {filename} a été supprimé avec succès.")