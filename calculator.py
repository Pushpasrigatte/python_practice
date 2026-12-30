"""import tkinter as tk #importing thr tkinter library

root=tk.Tk() # creates the main window

root.title("mini calculator") #used for window title

root.geometry("300x300")	# decides the Window size

root.mainloop()	# Keeps window running """


a=int(input("enter the 1st number:"))
b=int(input("enter the 2nd number:"))
c=input("enter operation that you want to perform:(+,-,*,/):")
operations=["+","-","*","/"]

if c==operations[0]:
    print(a+b)
elif c==operations[1]:
    print(a-b)
elif c==operations[2]:
    print(a*b)
elif c==operations[3]:
    if b==0:
        print("zero division error")
    else:
        print(a/b)
else:
    print("invalid operation")