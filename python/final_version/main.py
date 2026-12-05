
import customtkinter as ctk

#importing the different pyfiles
import TCP_Scan




ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Port Scanner")
        self.geometry("600x600")
        self.resizable(False, False)

        Welcome = ctk.CTkLabel(master=self, text="Welcome")
        Welcome.pack(anchor="center", pady=10)

        #options frame
        OPT_frm = ctk.CTkFrame(master=self, width=100, height=600)
        OPT_frm.pack(side="left", padx=10, pady=10)
        OPT_frm.pack_propagate(False)

        #each options button --------------------------------
        home = ctk.CTkButton(master=OPT_frm, text="Home", corner_radius=0, hover_color="dark grey")
        home.pack()

        new_scan = ctk.CTkButton(master=OPT_frm, text="New Scan", corner_radius=0, hover_color="dark grey", command=None)#REPLACE WITH FUNCTION TO OPEN NEW SCAN FRAME
        new_scan.pack()

        settings = ctk.CTkButton(master=OPT_frm, text="Settings", corner_radius=0, hover_color="dark grey", command=self.Settings)#REPLACE WITH FUNCTION TO OPEN SETTINGS FRAME
        settings.pack()

        history = ctk.CTkButton(master=OPT_frm, text="History", corner_radius=0, hover_color="dark grey")
        history.pack()

    
    def Settings(self):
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

        #change font size -------------------
        

        
        settings.mainloop()
    

    def new_scan(self):
        pass

    
if __name__ == "__main__":
    root = App()
    root.mainloop()