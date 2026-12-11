import tkinter as tk
vari = 0
clicknum = 1
inf = 1
cpc = 1
def click():
    global vari
    vari = vari+clicknum
    variabletext.config(text=vari)
    variabletext.pack(pady= 0)
    label.pack_forget()
    if vari>49:
        bonus1.place(relx=0, rely=0)
    else:
        bonus1.place_forget()

def buy():
    global vari
    vari = vari - 50
    if vari>49:
        bonus1.place(relx=0, rely=0)
    else:
        bonus1.place_forget()
    variabletext.config(text=vari)
    
    
window = tk.Tk()
window.geometry("1000x700")
#window.attributes("-fullscreen", True)
variabletext = tk.Label(window, text=0, font=("Arial", 40))
label = tk.Label(window, text="click the button", font=("Arial", 50))
label.pack(pady=10)
altf4 = tk.Label(window, text="Press Alt+F4 to quit", font=("Arial", 10))
altf4.pack()

button = tk.Button(window, text="button", font=("Comic Sans MS", 50), command=click)
button.place(relx=0.5, rely=0.5, anchor="center")

bonus1 = tk.Button(window, text="+2 per click \ncost: 50", font=("Arial", 20), command=buy)










window.mainloop()