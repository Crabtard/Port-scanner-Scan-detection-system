import tkinter as tk

Font1 = font=("Arial", 18)
#creats windows
root = tk.Tk() 
root.title("THIS IS A TEST") #can name the application
root.geometry("800x500") #sets the size
root.resizable(False, False) #stops it from getting resized
"""
#label creation
label = tk.Label(root, text="Welcome!", font=('Arial', 18))
label.pack(padx=20)

#textbox
textbox = tk.Text(root, height=10, font=16)
textbox.pack(pady=10)

#button
button = tk.Button(root, text="Click", font=("Arial",18))
button.pack()
"""


buttonframe = tk.Frame(root)
buttonframe.columnconfigure(0 ,weight=1)
buttonframe.columnconfigure(1 ,weight=1)
buttonframe.columnconfigure(2 ,weight=1)

btn1 = tk.Button(buttonframe, text="1", font=Font1)
btn1.grid(row=0, column=0, sticky=tk.W+tk.E)


btn2 = tk.Button(buttonframe, text="2", font=Font1)
btn2.grid(row=0, column=1, sticky=tk.W+tk.E) #how to do grid layout

buttonframe.pack(fill="x")#fill=x means the frame stretches througjout the x axis!

#place is another way to put things on
#e.g. 
test = tk.Button(root, text="12", font=Font1)
test.place(x=400, y=250, height=100, width=100) #place is a bit shitty maybe use by its self



root.mainloop()


