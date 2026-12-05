import customtkinter as ctk

app = ctk.CTk()
app.title("CustomTKinter Test")
app.geometry("400x400")
app.resizable(False, False)

#bg color
app.configure(fg_color="teal")

#app._set_appearance_mode("dark")
def command():
    print("Pressed")
#butttn
btn = ctk.CTkButton(master=app,fg_color="olive",text="Click Me", corner_radius=32, hover_color="Dark grey", command=command)
btn.place(relx=0.5, rely=0.5, anchor="center")

#label
lbl = ctk.CTkLabel(master=app, text="Hello World", text_color="white")
lbl.place(relx=0.5, rely=0.6, anchor="center")

#combobox
options = ["Option 1", "Option 2", "Option 3"]
cb = ctk.CTkComboBox(master=app, state="readonly",values=options, fg_color="OLIVE",dropdown_hover_color="dark grey",dropdown_fg_color="olive", corner_radius=12)
cb.set("Option 1")
cb.place(relx=0.5, rely=0.7, anchor="center")


#checkbox
chk = ctk.CTkCheckBox(master=app, text="Option", fg_color="olive", corner_radius=16, hover_color="dark grey")
chk.place(relx=0.5, rely=0.8, anchor="center")

#switch
swch = ctk.CTkSwitch(master=app, fg_color="dark grey", corner_radius=16)
swch.place(relx=0.5, rely=0.9, anchor="center")
#frame
frm = ctk.CTkFrame(master=app)

#frm.pack(expand=True)

#scrollable frame 
scroll_frm = ctk.CTkScrollableFrame(master=app, bg_color="dark grey")
scroll_frm.place(relx=0.5, rely=0.5, anchor="center")

#text entry + button + label + scrollable frame

def click():#example of showing input of entry in label
    text = entry.get()
    label.configure(text=text)
    


entry = ctk.CTkEntry(master=scroll_frm, fg_color="olive", border_color="olive")
enBtn = ctk.CTkButton(master=scroll_frm, text="Submit", fg_color="olive", corner_radius=16, hover_color="dark grey", command=click)

entry.pack(anchor="center", expand=True, pady=10)
enBtn.pack()

label = ctk.CTkLabel(master=scroll_frm, text="")
label.pack()

Port_enter = ctk.CTkEntry(master=scroll_frm, fg_color="olive", border_color="olive")
def on_select(value):
    if value == "Select your own ports":
        #Port_enter = ctk.CTkEntry(master=scroll_frm, fg_color="olive", border_color="olive")
        Port_enter.pack()
        
    else:
        Port_enter.pack_forget()
     
        print(f"Selected: {value}")
newcombobox = ctk.CTkComboBox(master=scroll_frm, values=["common TCP ports", "Common UDP ports", "first 1024 ports", "All ports", "Select your own ports"], fg_color="olive", dropdown_hover_color="dark grey", corner_radius=12, command=on_select)
newcombobox.pack()

app.mainloop()


