from tkinter import Tk
from tkinter import Label
from tkinter import Checkbutton
from tkinter import IntVar
from tkinter import Button

root = Tk ()
root . geometry ( "400x200" )
root . title ( "조각 피자 주문 프로그램" )


label = Label ( root ,  text = "피자" )
label . grid ( row = 0 ,  column = 0 )

pizza1 = IntVar ()
pizza2 = IntVar ()
pizza3 = IntVar ()

check1 = Checkbutton ( root ,  text = "치즈 피자 (3200원)" ,  variable = pizza1 )
check2 = Checkbutton ( root ,  text = "콤비네이션 피자 (3500원)" ,  variable = pizza2 )
check3 = Checkbutton ( root ,  text = "불고기 피자 (3600원)" ,  variable = pizza3 )

check1 . grid ( row = 0 ,  column = 0 )
check2 . grid ( row = 1 ,  column = 0 )
check3 . grid ( row = 2 ,  column = 0 )

btn = Button ( root ,  text = "주문" )
btn . grid ( row = 4 ,  column = 0 )

root . mainloop ()