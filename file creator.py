import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import sys
import os

os.chdir((os.path.dirname(os.path.abspath(__file__))))


def create():
    def cancel():
        eroot.destroy()
    def confirmerror():
        type = filetype.get()
        name = filename.get()
        text = filetext.get("1.0", "end-1c")
        fileg = (f"{name}.{type}")
        with open(fileg, "w", encoding="utf-8") as file:
            file.write(text)
        eroot.destroy()
    
    try:
        type = filetype.get()
        name = filename.get()
        text = filetext.get("1.0", "end-1c")
        fileg = (f"{name}.{type}")
        try:
            with open(fileg, "x", encoding="utf-8") as file:
                file.write(text)
            if not type=="":
                messagebox.showinfo("Success!", f"{name}.{type} has been created in {__file__}")
                
        except FileExistsError:
            eroot = tk.Toplevel()
            eroot.geometry("200x100")
            eroot.attributes("-fullscreen", True)
            eroot.configure(bg="red")
            warningtitle = tk.Label(eroot, text="WARNING!", font=("Arial", 110), bg=eroot["bg"])
            warningtitle.pack(pady=1)
            warningtext = tk.Label(eroot, text="This file already exists in this directory.", font=("Arial", 30), bg=eroot["bg"])
            warningtext.pack(pady=40)
            prompttext = tk.Label(eroot, text="Do you want to overwrite this file?", font=("Arial", 30), bg=eroot["bg"])
            prompttext.pack(pady=1)
            yesbtn = tk.Button(eroot, text="OVERWRITE", font=("Arial", 50), command=confirmerror)
            yesbtn.pack(pady=100)
            nobtn = tk.Button(eroot, text="CANCEL", font=("Arial", 50), command=cancel)
            nobtn.pack(padx=1)
            eroot.title("File aleady exists")
    except PermissionError, TypeError:
        messagebox.showinfo("Error", "The required fields are empty.")
root = tk.Tk()
root.geometry("400x400")
root.title("Create new file")
root.resizable(False, False)

title = tk.Label(root, text="File Creator", font=("Arial", 30, "bold"))
title.pack(pady=1)

filenametext = tk.Label(root, text="File Name:", font=("Arial", 10))
filenametext.pack(pady=1)

filename = tk.Entry(root, width=20)
filename.pack(pady=1)

filetypetext = tk.Label(root, text="File Extension: (txt, json, py, etc.)", font=("Arial", 10))
filetypetext.pack(pady=1)

filetype = tk.Entry(root, width=20)
filetype.pack(pady=1)

filetexttext = tk.Label(root, text="(Optional) Write in file:", font=("Arial", 10))
filetexttext.pack(pady=1)

filetext = tk.Text(root, width=20, height=9, font= ("Arial"))
filetext.pack(pady=1)
finalbutton = tk.Button(root, text="Create File", font=("Arial", 20), command=create)
finalbutton.pack(pady=10)
root.mainloop()
