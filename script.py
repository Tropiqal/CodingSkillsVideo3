from tkinter import *
from random import *

x=1

a=Tk()
a.title("The Flood Escape 2 Python Wheel")
a.geometry("450x200")

label1=Label(a, text="Remember: If you want another challenge, just run the program again!")
label1.place(x=50, y=10)

if x==1:
    a1=Label(a, text="Challenge", font=("Comic Sans MS", 30))
    a1.place(x=50, y=30)
    y=randint(1, 10)
    if y==1:
        b1=Label(a, text="Shiftlockless")
        b1.place(x=50, y=90)
    if y==2:
        b1=Label(a, text="Beat 3 maps in a row")
        b1.place(x=50, y=90)
    if y==3:
        b1=Label(a, text="Listen to the most annoying sound when playing Ignis Peaks")
        b1.place(x=50, y=90)
    if y==4:
        b1=Label(a, text="No mouse")
        b1.place(x=50, y=90)
    if y==5:
        b1=Label(a, text="Play on 10 FPS")
        b1.place(x=50, y=90)
    if y==6:
        b1=Label(a, text="Play with the max sensitivity")
        b1.place(x=50, y=90)
    if y==7:
        b1=Label(a, text="Beat a map in First Person")
        b1.place(x=50, y=90)
    if y==8:
        b1=Label(a, text="Beat a map without truss jumping")
        b1.place(x=50, y=90)
    if y==9:
        b1=Label(a, text="Set the slide key to space")
        b1.place(x=50, y=90)
    if y==10:
        b1=Label(a, text="Beat this: ezy5p*2")
        b1.place(x=50, y=90)


