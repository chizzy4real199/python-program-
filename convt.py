from tkinter import *
from tkinter import messagebox

def convert():
    f = float(entry.get())
    c = (5/9) * (f - 32)
    messagebox.showinfo("Result", f"Celsius = {c:.2f}°C")

root = Tk()
root.title("Temperature Converter")

Label(root, text="Enter Fahrenheit:").pack()

entry = Entry(root)
entry.pack()

Button(root, text="Convert", command=convert).pack()

root.mainloop()
