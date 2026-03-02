from tkinter import Tk
from tkinter import Button
from tkinter import Checkbutton
from tkinter import BooleanVar

oroot = Tk()
oroot.geometry("400x300")

check_value = {}
coffee = {0: "아메리카노", 1: "라떼", 2: "카푸치노", 3: "에스프레소"}

for i in range(len(coffee)):
    check_value[i] = BooleanVar()
    ocheckbutton1 = Checkbutton(oroot, text=coffee[i], variable=check_value[i])
    ocheckbutton1.pack()

# check_value[0] = BooleanVar()
# check_value[1] = BooleanVar()
# check_value[2] = BooleanVar()
# check_value[3] = BooleanVar()

# check_value[0].set(True)
# value = check_value[0].get()
# print(value)



# ocheckbutton1 = Checkbutton(oroot, text=coffee[0], variable=check_value[0])
# ocheckbutton2 = Checkbutton(oroot, text=coffee[1], variable=check_value[1])
# ocheckbutton3 = Checkbutton(oroot, text=coffee[2], variable=check_value[2])
# ocheckbutton4 = Checkbutton(oroot, text=coffee[3], variable=check_value[3])

# ocheckbutton1.pack()
# ocheckbutton2.pack()
# ocheckbutton3.pack()
# ocheckbutton4.pack()


def buy():
    for i in check_value:
        if check_value[i].get()== True:
            print(coffee[i])
    



        
    # if check_value[1].get()== True:
    #     print(coffee[1])
    # if check_value[3].get()== True:
    #     print(coffee[2])
    # if check_value[3].get()== True:
    #     print(coffee[3])

    # print(coffee[)
    # print(value2)
    # print(value3)
    # print(value4)




obtn = Button(oroot, text="주문", command=buy)
obtn.pack()

oroot.mainloop()