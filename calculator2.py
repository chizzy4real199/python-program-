from tkinter import *

def press(value):
    entry.insert(END, value)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, END)
        entry.insert(0, "Error")

def clear():
    entry.delete(0, END)

root = Tk()
root.title("Calculator")

entry = Entry(root, width=20)
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

for i in range(4):
    for j in range(4):
        text = buttons[i][j]

        if text == "=":
            Button(root, text=text, width=5,
                   command=calculate).grid(row=i+1, column=j)
        else:
            Button(root, text=text, width=5,
                   command=lambda x=text: press(x)).grid(row=i+1, column=j)

Button(root, text="Clear", width=22,
       command=clear).grid(row=5, column=0, columnspan=4)

root.mainloop()