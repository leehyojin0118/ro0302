# import tkinter

# # 1. 위젯생성
# otk = tkinter.Tk()                                    #부모 버튼 위젯
# obtn = tkinter.Button(otk, text="click" )             #자식 버튼 위젯

# # 2. 위제 배치
# obtn.pack()
# # 3.이벤트 바인딩
# otk.mainloop()


# print("===================================================================")

# # from tkinter import*
# from tkinter import Tk, Button
# otk = Tk()
# otk.geometry("100x150+400+400")
# obtn = Button(otk, text="click")
# obtn.pack()
# obtn.mainloop()

print("===================================================================")


# from tkinter import Tk, Button

# def order(event):
#     print("주문 하세요")

# otk = Tk()
# otk.geometry("400x300")
# obtn = Button(otk, text="주문")

# obtn.bind("<Button-1>",order)

# obtn.pack()
# obtn.mainloop()






import tkinter 

def msg():
    print("start tkinter ")

root = tkinter.Tk()

mlabel = tkinter.Label(root, text="시작레이블")
mlabel.pack(side="top")

mbutton = tkinter.Button(root, text="시작버튼", command=msg)
mbutton.pack(side="bottom")

root.mainloop()




