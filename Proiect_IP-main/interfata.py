import tkinter as tk
from tkinter import filedialog
import os
import criptare

cheie = bytes.fromhex(open('cheie.txt').read())

window = tk.Tk()
window.title("Encrypted folder")
window.geometry("800x600")

title = tk.Label(window, text="Encrypted Folder")
title.pack()

frame_butoane = tk.Frame(window)
frame_butoane.pack(pady=10)
entry_folder = tk.Entry(window, width=60)
entry_folder.pack(padx=5)
label_fisiere = tk.Label(window, text="", justify="left")
label_fisiere.pack()


def apasat_alege():
    folder = filedialog.askdirectory()
    if folder != "":
        entry_folder.delete(0, tk.END)
        entry_folder.insert(0, folder)


button_alege = tk.Button(
    frame_butoane, text="Alege folder", command=apasat_alege)
button_alege.grid(row=0, column=0, padx=5)


def apasat_encrypt():
    folder = entry_folder.get()
    if os.path.isdir(folder):
        criptare.cripteaza_folder(folder, cheie)
        title.config(text="Folder criptat")
        apasat_list()
    else:
        label_fisiere.config(text="Folderul nu exista")


button_encrypt = tk.Button(
    frame_butoane, text="Encrypt", command=apasat_encrypt)
button_encrypt.grid(row=0, column=1, padx=5)


def apasat_decrypt():
    folder = entry_folder.get()
    if os.path.isdir(folder):
        criptare.decripteaza_folder(folder, cheie)
        title.config(text="Folder decriptat")
        apasat_list()
    else:
        label_fisiere.config(text="Folderul nu exista")


button_decrypt = tk.Button(
    frame_butoane, text="Decrypt", command=apasat_decrypt)
button_decrypt.grid(row=0, column=2, padx=5)


def apasat_list():

    folder = entry_folder.get()
    if os.path.isdir(folder):
        fisiere = os.listdir(folder)
        if len(fisiere) == 0:
            label_fisiere.config(text="Folderul e gol")
        else:
            label_fisiere.config(text="\n".join(fisiere))
    else:

        label_fisiere.config(text="Folderul nu exista")


button_list = tk.Button(frame_butoane, text="List", command=apasat_list)
button_list.grid(row=0, column=3, padx=5)


window.mainloop()
