
from tkinter import Tk, Button
#버튼위젯
otk = Tk()
otk.title("배치 학습")
otk.geometry("400x300")
obtn1 = Button(otk, text="push1")
obtn2 = Button(otk, text="push2")
obtn3 = Button(otk, text="push3")

obtn1.pack(side="left")
obtn2.pack(side="right")
obtn3.pack(side="top")

obtn1.mainloop()

