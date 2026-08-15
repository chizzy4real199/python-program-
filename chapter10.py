from tkinter import *
import random

root = Tk()

values = ['A', 'A', 'B', 'B', 'C', 'C', 'D', 'D']
random.shuffle(values)

buttons = []
first = None

def click(index):
    global first

    buttons[index]["text"] = values[index]

    if first is None:
        first = index
    else:
        if values[first] == values[index] and first != index:
            buttons[first]["state"] = DISABLED
            buttons[index]["state"] = DISABLED
        else:
            root.after(500, lambda: hide(first, index))
        first = None

def hide(i, j):
    buttons[i]["text"] = ""
    buttons[j]["text"] = ""

for i in range(8):
    b = Button(root, text="", width=8, height=4,
               command=lambda x=i: click(x))
    b.grid(row=i//4, column=i%4)
    buttons.append(b)

root.mainloop()