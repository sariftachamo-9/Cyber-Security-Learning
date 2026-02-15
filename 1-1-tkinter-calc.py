import tkinter as tk

#functions
def btnclick(number):
    global val
    val = val + str(number)
    data.set(val)

def btnclear():
    global val
    val=""
    data.set("")

def btnEqual():
    global val
    result =str(eval(val))
    data.set(result)
    val=result

val=""
root=tk.Tk()
root.title("Tkinter Calculator")
root.geometry("300x400")
data= tk.StringVar()

display=tk.Entry(root, textvariable=data, bg="blue", font=("ariel",20))
display.grid(row=0,column=0,columnspan=4,padx=10)

#buttons
btn1= tk.Button(root,text="1",command=lambda:btnclick(1))
btn1.grid(row=1,column=0)

btn2= tk.Button(root,text="2",command=lambda:btnclick(2))
btn2.grid(row=1,column=1)

btn3= tk.Button(root,text="3",command=lambda:btnclick(3))
btn3.grid(row=1,column=2)

btn4= tk.Button(root,text="4",command=lambda:btnclick(4))
btn4.grid(row=2,column=0)

btn5= tk.Button(root,text="5",command=lambda:btnclick(5))
btn5.grid(row=2,column=1)

btn6= tk.Button(root,text="6",command=lambda:btnclick(6))
btn6.grid(row=2,column=2)

btn7= tk.Button(root,text="7",command=lambda:btnclick(7))
btn7.grid(row=3,column=0)

btn8= tk.Button(root,text="8",command=lambda:btnclick(8))
btn8.grid(row=3,column=1)

btn9= tk.Button(root,text="9",command=lambda:btnclick(9))
btn9.grid(row=3,column=2)

btn11= tk.Button(root,text="+",command=lambda:btnclick("+"))
btn11.grid(row=1,column=3)

btn12= tk.Button(root,text="-",command=lambda:btnclick("-"))
btn12.grid(row=2,column=3)

btn13= tk.Button(root,text="*",command=lambda:btnclick("*"))
btn13.grid(row=3,column=3)

btn14= tk.Button(root,text="/",command=lambda:btnclick("/"))
btn14.grid(row=4,column=0)

btn15= tk.Button(root,text="=",command=lambda:btnEqual())
btn15.grid(row=4,column=1)

btn16= tk.Button(root,text="C",command=lambda:btnclear(23))
btn16.grid(row=4,column=2)

btn10= tk.Button(root,text="0",command=lambda:btnclick(0))
btn10.grid(row=4,column=3   )


root.mainloop()