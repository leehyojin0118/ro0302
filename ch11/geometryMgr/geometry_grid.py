
from tkinter import Tk, Button
#버튼위젯
otk = Tk()
otk.title("배치 학습")
otk.geometry("400x300")
obtn1 = Button(otk, text="push1")
obtn2 = Button(otk, text="push2")
obtn3 = Button(otk, text="push3")

obtn1.grid(row=2,column=0)
obtn2.grid(row=1,column=1)
obtn3.grid(row=0,column=4)

obtn1.mainloop()

