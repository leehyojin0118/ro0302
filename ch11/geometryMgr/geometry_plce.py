
from tkinter import Tk, Button
#버튼위젯
otk = Tk()
otk.title("배치 학습")
otk.geometry("400x300")
obtn1 = Button(otk, text="push1")
obtn2 = Button(otk, text="push2")
obtn3 = Button(otk, text="push3")

obtn1.place(x=10,y=60)
obtn2.place(x=140,y=60)
obtn3.place(x=80,y=10)

obtn1.mainloop()

