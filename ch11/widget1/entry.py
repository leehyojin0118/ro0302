from tkinter import Tk
from tkinter import Label
from tkinter import Entry
from tkinter import StringVar



otk = Tk()
otk.geometry("400x300")

ostring = StringVar()
# textvariable : 값 변화 자동 반영
oentry = Entry(otk, textvariable=ostring)

olabel = Label(otk,textvariable=ostring)


oentry.pack()
olabel.pack()

otk.mainloop()

