import tkinter as tk
import vgui.view as view
import vgui.create as create
import function.panel as fpanel

class Panel():
    def __init__(self, master=None, **kwargs):

        Frame = tk.Tk()
        fpanel.Center(Frame, 400, 650)
        Frame.title("Gestionnaire de Devis")
        Frame.protocol("WM_DELETE_WINDOW", Frame.quit)

        btnView = tk.Button(Frame, text="Voir Devis")
        btnView.pack(pady=10)
        btnView.configure(command=lambda: self.changePanel(Frame, "view"))

        btnCreate = tk.Button(Frame, text="Créer Devis")
        btnCreate.pack(pady=10)
        btnCreate.configure(command=lambda: self.changePanel(Frame, "create"))

        Frame.mainloop()
        self.Frame = Frame

    def setTitle(self, title):
        self.Frame.title(title)

    def changePanel(_, Main, panel):
        for widget in Main.winfo_children():
            widget.destroy()

        if panel == "view":
            view.View(Main)
        elif panel == "create":
            create.Create(Main)