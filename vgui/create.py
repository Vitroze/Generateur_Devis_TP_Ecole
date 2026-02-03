import tkinter as tk
import function.panel as fpanel
import function.devis as fdevis

class Create:
    def __init__(self, vgMain):
        scrollable_frame = fpanel.CreateScroll(vgMain)
        self.compagny, self.client, self.date, self.tItems = None, None, None, []

        compagny, entryCompagny = fpanel.CreateTextEntry(scrollable_frame, "Société :", "Nom de la société")
        compagny.pack(pady=5, padx=10, fill="x")

        client, entryClient = fpanel.CreateTextEntry(scrollable_frame, "Client :", "Nom du client")
        client.pack(pady=5, padx=10, fill="x")
        date, entryDate = fpanel.CreateTextEntry(scrollable_frame, "Date :", "JJ/MM/AAAA")
        date.pack(pady=5, padx=10, fill="x")        
        btnAddItem = tk.Button(scrollable_frame, text="Ajouter un article")
        btnAddItem.pack(pady=10)
        btnAddItem.configure(command=lambda: self.addItem())

        btnSend = tk.Button(scrollable_frame, text="Générer Devis")
        btnSend.pack(pady=10)
        btnSend.configure(command=self.sendData)
        self.compagny, self.client, self.date, self.scrollable_frame = entryCompagny, entryClient, entryDate, scrollable_frame

    def sendData(self):
        fdevis.generate_devis(self.compagny.get(), self.client.get(), self.date.get(),
            [{"description": item["description"], "quantity": int(item["quantity"]), "price": float(item["price"])} for item in self.tItems]
        )

    def addItem(self, sDescription="", iQuantity=0, fPrice=0.0):
        itemFrame = tk.Frame(self.scrollable_frame, borderwidth=1, relief="solid")
        itemFrame.pack(pady=5, padx=10, fill="x")
        self.tItems.append({"frame": itemFrame, "description": sDescription, "quantity": iQuantity, "price": fPrice})
        description, entryDescription = fpanel.CreateTextEntryData(itemFrame, "Description :", sDescription or "Description de l'article", "description", self.tItems[-1])
        description.pack(pady=5, padx=10, fill="x")
        quantity, entryQuantity = fpanel.CreateTextEntryData(itemFrame, "Quantité :", str(iQuantity) or "0", "quantity", self.tItems[-1], True)
        quantity.pack(pady=5, padx=10, fill="x")
        price, entryPrice = fpanel.CreateTextEntryData(itemFrame, "Prix Unitaire (€) :", str(fPrice) or "0.00", "price", self.tItems[-1], True)
        price.pack(pady=5, padx=10, fill="x")
        btnRemove = tk.Button(itemFrame, text="Supprimer l'article")
        btnRemove.pack(pady=5, padx=10)
        btnRemove.configure(command=lambda: self.removeItem(itemFrame))

    def removeItem(self, itemFrame):
        for item in self.tItems:
            if item["frame"] != itemFrame: continue
            itemFrame.destroy()
            self.tItems.remove(item)
            break