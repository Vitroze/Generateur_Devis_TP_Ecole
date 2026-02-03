import function.panel as fpanel
from tkinter import Tk, Label, Button, font

def alertBox(sTitle, sDescription):
    DFrame_Alert = Tk()
    DFrame_Alert.title(f"Editor Portfolio - {sTitle}")

    f = font.Font(font=("Arial", 12))
    w = f.measure(sDescription)

    width = w + 250
    fpanel.Center(DFrame_Alert, width, 150)

    DFrame_Alert.bind("<Return>", lambda e: DFrame_Alert.destroy())
    DFrame_Alert.bind("<FocusOut>", lambda e: DFrame_Alert.destroy())

    DLabel = Label(DFrame_Alert, text=sDescription, font=f)
    DLabel.place(x=width // 2, y=40, anchor="center")

    DButton = Button(DFrame_Alert, text="OK", command=lambda: DFrame_Alert.destroy())
    DButton.place(width=120, height=40, x=width // 2, y=100, anchor="center")
    
    DFrame_Alert.focus_force()
    DFrame_Alert.mainloop()