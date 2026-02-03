import tkinter as tk

def Center(DFrame, iW, iH):
    DFrame.geometry(f"{iW}x{iH}+{int(DFrame.winfo_screenwidth() / 2 - iW / 2)}+{int(DFrame.winfo_screenheight() / 2 - iH / 2)}")

def CreateTextEntry(Panel, Label, sPlaceHolder):
    frame = tk.Frame(Panel)
    lbl = tk.Label(frame, text=Label, font=("Arial", 14))
    lbl.pack(pady=5, padx=10, anchor="w")

    entry = tk.Entry(frame, font=("Arial", 12))
    entry.insert(0, sPlaceHolder)
    entry.pack(pady=5, padx=10, fill="x")

    return frame, entry

def changeValue(entry, sType, lData, only_num):
    sValue = entry.get()
    if not sValue.isdigit() and only_num:
        sValue = "".join(filter(str.isdigit, sValue))
        entry.delete(0, tk.END)
        entry.insert(0, sValue)

    lData[sType] = sValue

def CreateTextEntryData(Panel, Label, sPlaceHolder, sType, lData, only_num=False):
    frame, entry = CreateTextEntry(Panel, Label, sPlaceHolder)
    entry.bind("<KeyRelease>", lambda event, e=entry: changeValue(e, sType, lData, only_num))
    return frame, entry

def CreateScroll(vgMain):
    canvas = tk.Canvas(vgMain, width=vgMain.winfo_width(), height=vgMain.winfo_height() - 10)
    canvas.place(x=0, y=0)

    Scroll = tk.Scrollbar(vgMain, orient=tk.VERTICAL, command=canvas.yview)
    Scroll.place(x=vgMain.winfo_width() - 15, y=0, height=vgMain.winfo_height() - 10)
    scrollable_frame = tk.Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=Scroll.set)
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    canvas.bind_all("<MouseWheel>", _on_mousewheel)

    return scrollable_frame