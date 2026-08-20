from tkinter import *

root = Tk()
root.title("Calculator")

Entry(root, width=20).grid(row=0, column=0, columnspan=4)

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

for i in range(4):
    for j in range(4):
        Button(root, text=buttons[i][j], width=5, height=2).grid(row=i+1, column=j)

root.mainloop()