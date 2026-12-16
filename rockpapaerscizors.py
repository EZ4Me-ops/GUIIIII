from tkinter import *
from tkinter import messagebox
import random
from random import *

screen=Tk()
screen.geometry("760x390")
screen.config(bg="#000080")

comscore=0

playerscore=0



optiion=["rock","paper","sizor"]

title=Label(screen,fg="#8c8c8c",text="wecome to rock papaer and sissor hwhwhwhwh",font=(12))
title.grid(row=0,column=0,padx=10,columnspan=3)

bt1=Button(screen,text="Rock",bg="#8c8c8c",command=lambda:bt("rock"))
bt1.grid(row=1,column=0,padx=24)

bt2=Button(screen,text="paper",bg="#8c8c8c",command=lambda:bt("paper"))
bt2.grid(row=1,column=1,padx=24)

bt3=Button(screen,text="sizor",bg="#8c8c8c",command=lambda:bt("sizor"))
bt3.grid(row=1,column=2,padx=24)


score=Label(screen,text="score",bg="#8c8c8c")
score.grid(row=2,column=0,pady=40)


computor1=Label(screen,text="computor_score")
computor1.grid(row=3,column=1,pady=20,padx=30)

person1=Label(screen,text="person_score")
person1.grid(row=3,column=2,pady=20,padx=30)

computor2=Label(screen,text="computor_selection")
computor2.grid(row=4,column=1,pady=20,padx=30)

person2=Label(screen,text="person_selection")
person2.grid(row=4,column=2,pady=20,padx=30)


result=Label(screen,)
result.grid(row=2,column=2,pady=40)

def bt(person):
    global playerscore,comscore
    print(person)
    person2.config(text="person_selection  "+person)
    com=choice(optiion)
    computor2.config(text="computor_selection  "+com)



    if person==com:
        result.config(text="ITS A TIE !")

    elif(person=="rock"and com=="paper")or(person=="paper"and com=="sizor")or(person=="sizor"and com=="rock"):
        result.config(text="lol you lost so bad ")
        comscore+=1
    else:
        result.config(text="YUPIEE YOU DONT SUCK !!!!!")
        playerscore+=1

    computor1.config(text="computorscore"+str(comscore))
    person1.config(text="playerscore"+str(playerscore))
    










































screen.mainloop()