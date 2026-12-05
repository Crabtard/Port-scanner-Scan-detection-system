import customtkinter as ctk

root = ctk.CTk()
root.title("Port Scanner")
root.geometry("600x600")
root.resizable(False, False)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

Welcome = ctk.CTkLabel(master=root, text="Welcome")
Welcome.pack(anchor="center", pady=10)

#home -----------------------------------------------
def Home():
    scan_frm.pack_forget()
    hst_frm.pack_forget()
    
#new scan frame--------------------------------------
scan_frm = ctk.CTkFrame(master=root, width=500, height=600)
scan_frm.pack_propagate(False)
def New_scan():
    scan_frm.pack_forget()
    Welcome.pack_forget()
    scan_frm.pack(side="right", padx=10, pady=10)
    scan_frm.pack_propagate(False)

#settings frame--------------------------------------

def Settings(): #need to make is so that it only opens once 26/03/25
    
    settings = ctk.CTkToplevel(root)
    settings.title("Settings")
    settings.geometry("400x200")
    settings.resizable(False, False)


    scroll_frm = ctk.CTkScrollableFrame(master=settings, bg_color="dark grey")
    scroll_frm.pack(expand=True, fill="both")

    settings_lbl = ctk.CTkLabel(master=scroll_frm, text="Settings")
    settings_lbl.pack(side="top", pady=10)
    
    #-----Theme-----------------------------------------
    def theme_change(value):
        if value == "Dark":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")
    theme_lbl = ctk.CTkLabel(master=scroll_frm, text="Select Theme")
    theme_lbl.pack(side="left", pady=10)

    theme_cb = ctk.CTkComboBox(master=scroll_frm, state="readonly", values=["Dark", "Light"], dropdown_hover_color="dark grey", command=theme_change)
    theme_cb.set("Dark")
    theme_cb.pack(side="left", pady=10)
    

    
    settings.mainloop()






#history frame---------------------------------------
hst_frm = ctk.CTkFrame(master=root, width=500, height=600)


#options frame
OPT_frm = ctk.CTkFrame(master=root, width=100, height=600)
OPT_frm.pack(side="left", padx=10, pady=10)
OPT_frm.pack_propagate(False)

#each options button --------------------------------
home = ctk.CTkButton(master=OPT_frm, text="Home", corner_radius=0, hover_color="dark grey")
home.pack()

new_scan = ctk.CTkButton(master=OPT_frm, text="New Scan", corner_radius=0, hover_color="dark grey", command=New_scan)
new_scan.pack()

settings = ctk.CTkButton(master=OPT_frm, text="Settings", corner_radius=0, hover_color="dark grey", command=Settings)
settings.pack()

history = ctk.CTkButton(master=OPT_frm, text="History", corner_radius=0, hover_color="dark grey")
history.pack()













root.mainloop()