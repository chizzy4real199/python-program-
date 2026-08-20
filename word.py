from tkinter import *
import random
import string

def generate():
    global word
    word = ''.join(random.choices(string.ascii_lowercase, k=6))
    display.delete(0, END)
    display.insert(0, word)
    user.delete(0, END)
    result.config(text="")

def check(event):
    if user.get() == word:
        result.config(text="Correct!")
    else:
        result.config(text="Keep typing...")

root = Tk()

display = Entry(root)
display.pack()

user = Entry(root)
user.pack()

Button(root, text="Generate", command=generate).pack()

result = Label(root, text="")
result.pack()

user.bind("<KeyRelease>", check)

root.mainloop()