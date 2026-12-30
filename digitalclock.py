from tkinter import *
from time import strftime
screen=Tk()
# screen.geometry("350x350"
screen.config(background="grey")

date=Label(screen,font=("sans-serif",50),background="grey")
date.pack()

clock=Label(screen,font=("sans-serif",50),background="grey")
clock.pack()



def timer():
    temir=strftime("%I/%M/%S %p")
    clock.config(text=temir)
    datee=strftime("%a-%d-%b-%Y")
    date.config(text=datee)
    clock.after(1000,timer)
    

timer()
screen.mainloop()

