import tkinter as tk
import function.devis as fdevis
import vgui.create as create

class View:
    def __init__(self, vgMain):
        self.vgMain = vgMain
        canvas = tk.Canvas(vgMain, width=vgMain.winfo_width(), height=370)
        canvas.place(x=0, y=0)

        Scroll = tk.Scrollbar(vgMain, orient=tk.VERTICAL, command=canvas.yview)
        Scroll.place(x=vgMain.winfo_width() - 15, y=0, height=370)

        scrollable_frame = tk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=Scroll.set)

        for namefile in fdevis.get_devis_list():
            vgFrame = tk.Frame(scrollable_frame, borderwidth=1, relief="solid")
            vgFrame.pack(pady=5, padx=10, fill="x")

            vgLabel = tk.Label(vgFrame, text=namefile.replace(".json", ""), font=("Arial", 14))
            vgLabel.pack(pady=10, padx=10)

            vgButtonDelete = tk.Button(vgFrame, text="Supprimer")
            vgButtonDelete.configure(command=lambda n=namefile: fdevis.delete_devis(n))
            vgButtonDelete.pack(pady=5, padx=10, side="right")

            vgButtonEdit = tk.Button(vgFrame, text="Éditer")
            vgButtonEdit.configure(command=lambda n=namefile: self.editDevis(n))
            vgButtonEdit.pack(pady=5, padx=10, side="right")
    
    def editDevis(self, namefile):
        devis = fdevis.load_devis(namefile)

        create_panel = create.Create(self.vgMain)
        create_panel.compagny.delete(0, tk.END)
        create_panel.compagny.insert(0, devis["company"])
        create_panel.client.delete(0, tk.END)
        create_panel.client.insert(0, devis["client"])
        create_panel.date.delete(0, tk.END)
        create_panel.date.insert(0, devis["date"])
        for item in devis["items"]:
            create_panel.addItem(item["description"], item["quantity"], item["price"])