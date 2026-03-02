
from tkinter import Tk, Button
#버튼위젯
otk = Tk()
otk.geometry("400x300")
obtn1 = Button(otk, text="push1")
obtn2 = Button(otk, text="push2")
obtn3 = Button(otk, text="push3")

obtn1.pack()
obtn2.pack()
obtn3.pack()

obtn1.mainloop()

