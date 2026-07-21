import tkinter  as tk

root = tk.Tk()            # Create the main window in the frame
# root.title("My First App") # Window title
root.title("Calculator")
root.geometry("400x300")   # Size (width x height)

label = tk.Label(root, text="Hello, Tkinter!")
label.pack(padx=20,pady=20)

textbox =tk.Text(root, height=5) 
textbox.pack()

# just for buttons
# button = tk.Button(root, text="Addition", command=lambda: print("Button clicked!"))
# button.pack(padx=20,pady=10)

# button = tk.Button(root, text="Subtract")
# button.pack(padx=40,pady=20)

# button = tk.Button(root, text="Multiply")
# button.pack(padx=20,pady=20)

# button = tk.Button(root, text="Division")
# button.pack(padx=20,pady=20)

#now we need button frame so
buttonframe = tk.Frame(root)
#since we can make the grid using the row and column rowconf/colconfig
buttonframe.columnconfigure(0,weight=1)
buttonframe.columnconfigure(1,weight=1)

button1 = tk.Button(buttonframe, text="Addition", command=lambda: print("Button clicked!"))
button1.grid(row=0,column=0)

button2 = tk.Button(buttonframe, text="Subtract")
button2.grid(row=1,column=0)

button3 = tk.Button(buttonframe, text="Multiply")
button3.grid(row=0,column=1)

button4 = tk.Button(buttonframe, text="Division")
button4.grid(row=1,column=1)

buttonframe.pack(fill="x")

root.mainloop()  # Keeps the window running
