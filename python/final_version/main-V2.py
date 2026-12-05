import customtkinter as ctk

from tkinter import messagebox


#importing the different pyfiles
import PortScanner
import scan_detection_v2



ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        

        self.title("Port Scanner")
        self.geometry("600x600")
        self.resizable(False, False)

        self.Welcome = ctk.CTkLabel(master=self, text="Welcome")
        self.OPT_frm = ctk.CTkFrame(master=self, width=100, height=600)
        #self.scan_frm = ctk.CTkFrame(master=self, width=600, height=600)


        self.OPT_frm.pack(side="left", padx=10, pady=10)

        #each options button --------------------------------
        home = ctk.CTkButton(master=self.OPT_frm, text="Home", corner_radius=0, hover_color="dark grey", command=self.Home)
        home.pack()

        New_scan = ctk.CTkButton(master=self.OPT_frm, text="New Scan", corner_radius=0, hover_color="dark grey", command=self.new_scan)#REPLACE WITH FUNCTION TO OPEN NEW SCAN FRAME
        New_scan.pack()

        settings = ctk.CTkButton(master=self.OPT_frm, text="Settings", corner_radius=0, hover_color="dark grey", command=self.Settings)#REPLACE WITH FUNCTION TO OPEN SETTINGS FRAME
        settings.pack()

        history = ctk.CTkButton(master=self.OPT_frm, text="History", corner_radius=0, hover_color="dark grey", command=self.history)
        history.pack()

        self.scan_detectionbtn = ctk.CTkButton(master=self.OPT_frm, text="Scan Detection", corner_radius=0, hover_color="dark grey", command=self.scan_detection)
        self.scan_detectionbtn.pack()
    


    def Home(self):
        #closes the scan frame and history frame if they are open
      
        #self.scan_frm.pack_forget()
            #self.hst_frm.pack_forget()
        
        
        self.configure(fg_color="teal")
      
        self.Welcome.pack(anchor="center", pady=10)

        #options frame
        
        self.OPT_frm.pack(side="left", padx=10, pady=10)
        self.OPT_frm.pack_propagate(False)

        #moved to init because when the home button was pressed it kept adding more buttons to the frame
        '''#each options button --------------------------------
        home = ctk.CTkButton(master=self.OPT_frm, text="Home", corner_radius=0, hover_color="dark grey", command=self.Home)
        home.pack()

        New_scan = ctk.CTkButton(master=self.OPT_frm, text="New Scan", corner_radius=0, hover_color="dark grey", command=self.new_scan)#REPLACE WITH FUNCTION TO OPEN NEW SCAN FRAME
        New_scan.pack()

        settings = ctk.CTkButton(master=self.OPT_frm, text="Settings", corner_radius=0, hover_color="dark grey", command=self.Settings)#REPLACE WITH FUNCTION TO OPEN SETTINGS FRAME
        settings.pack()

        history = ctk.CTkButton(master=self.OPT_frm, text="History", corner_radius=0, hover_color="dark grey")
        history.pack()'''
    
    def new_scan(self):

      
        
        self.ports = []
        
        #self.scan_frm.pack_forget()
        self.scan_frm = ctk.CTkFrame(master=self, width=600, height=600)

        self.Welcome.pack_forget()
        #self.scan_frm = ctk.CTkFrame(master=self, width=500, height=600)
        self.OPT_frm.pack_forget()
        self.scan_frm.pack(side="right", padx=10, pady=10)
        self.scan_frm.pack_propagate(False)

        info_lbl = ctk.CTkLabel(master=self.scan_frm, text="Enter Target IP and \n Target ports (with commas in between)")
        info_lbl.pack(anchor="center")



        IP_input = ctk.CTkEntry(master=self.scan_frm, placeholder_text="Input Target IP", text_color="light green")
        IP_input.pack(anchor="center", pady=2)



        Ports_input = ctk.CTkEntry(master=self.scan_frm, placeholder_text="Input Target Ports", text_color="light green", state="disabled")
        Ports_input.pack(anchor="center", pady=2)
        
        #gets ip and port input
        self.ip = ""
        #self.input_port = Ports_input.get()
        #Ports_input.pack(anchor="center", pady=10)
        def select(value): #here it makes it so user has choice to input ports or use the ones that are already there
            self.ports.clear()
            if value == "Select your own ports":
                self.ports.clear()
                Ports_input.configure(state="normal", placeholder_text="Input Target Ports")
            elif value == "first 1024 ports":
                Ports_input.configure(state="disabled")  
                for i in range(0, 1024):
                    self.ports.append(i)
            
            elif value == "common TCP ports":
                Ports_input.configure(state="disabled")
                common_tcp_ports = [20, 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 3306] 
                for i in common_tcp_ports:
                    self.ports.append(i)
                    print(self.ports)

            else:
                Ports_input.configure(state="disabled")
                print(f"Selected: {value}")
        newcombobox = ctk.CTkComboBox(master=self.scan_frm, values=["common TCP ports", "Common UDP ports", "first 1024 ports", "All ports", "Select your own ports"],  dropdown_hover_color="dark grey", command=select)
        newcombobox.pack()
        newcombobox.set("--choose option--")
            
        

        lbl = ctk.CTkLabel(master=self.scan_frm, text="")
       

        def confirm():
            #self.ports.clear() #added this to clear the ports list so it doesn't keep adding more when pressing confirm btn
            #self.ports = []
            
            self.ip = IP_input.get()
            self.input_port = Ports_input.get()

            if self.ip == None: #no ip entered == error popup
                messagebox.showerror("Error", "Please enter an ip address")

            else: #if no number is entered == error message popup
                if self.ip !=  None:

                    
                    '''for i in self.input_port.split(","): #removes commas from input
                        if i != int:
                            messagebox.showerror("Error", "Please enter a valid port number(s)")'''

            

                    for port in self.input_port.split(","):
                        try:
                            self.ports.append(int(port.strip()))
                        except ValueError:
                            print("skipping invalid port")
                        

                    for i in self.ports:
                        if i < 0 or i > 65535:
                            messagebox.showerror("Error", "Please enter a valid port number(s)")
                            self.ports.clear()

                        elif len(self.ports) == 0:
                            messagebox.showerror("Error", "Please enter a valid port number(s)")

                      
                
            lbl.configure(text=f"Target IP: {self.ip}\nTarget Ports: {self.ports}")
        
        confirm_btn = ctk.CTkButton(master=self.scan_frm, text="Confirm",  hover_color="dark grey", command=confirm)
        confirm_btn.pack(anchor="center", pady=5)
        lbl.pack(anchor="center", pady=2)
      
#scan choice/scan type/results frame
        self.results_frm = ctk.CTkScrollableFrame(master=self.scan_frm, width=200, height=200, fg_color="lime green") 
        
        def scan_choice(value):
            scan_type = scan_choice.get()
            
            if scan_type == "TCP":
                
                TCPScan = PortScanner.Port_Scanner(self.ip, self.ports)
                scan_complete = TCPScan.TCPscan()
                display = "\n".join(scan_complete)#help from stack overflow --- this displays the results in a readable format -- .join makes resuts array into string amd \n splits each result omto a new line 🔥
                self.results = ctk.CTkLabel(master=self.results_frm, text="Scan Results --- TCP", text_color="black")
                self.results.pack(side="top", pady=10)

                self.Shw_results = ctk.CTkLabel(master=self.results_frm, text=display, text_color="black")
                self.Shw_results.pack(side="top", pady=10)

                #make save button and use log function from PortScanner.py to save the results to a file
            elif scan_type == "UDP":
                UDPScan = PortScanner.Port_Scanner(self.ip, self.ports)
                scan_complete = UDPScan.UDPscan()
                display = "\n".join(scan_complete)
                self.results = ctk.CTkLabel(master=self.results_frm, text="Scan Results --- UDP", text_color="black")
                self.results.pack(side="top", pady=10)

                self.Shw_results = ctk.CTkLabel(master=self.results_frm, text=display, text_color="black")
                self.Shw_results.pack(side="top", pady=10)

            elif scan_type == "SYN":
                SYNScan = PortScanner.Port_Scanner(self.ip, self.ports)
                scan_complete = SYNScan.SYNscan()
                display = "\n".join(scan_complete)
                self.results = ctk.CTkLabel(master=self.results_frm, text="Scan Results --- SYN", text_color="black")
                self.results.pack(side="top", pady=10)

                self.Shw_results = ctk.CTkLabel(master=self.results_frm, text=display, text_color="black")
                self.Shw_results.pack(side="top", pady=10)

            elif scan_type == "FIN":
                FINScan = PortScanner.Port_Scanner(self.ip, self.ports)
                scan_complete = FINScan.FINscan()
                display = "\n".join(scan_complete)
                self.results = ctk.CTkLabel(master=self.results_frm, text="Scan Results --- FIN", text_color="black")
                self.results.pack(side="top", pady=10)

                self.Shw_results = ctk.CTkLabel(master=self.results_frm, text=display, text_color="black")
                self.Shw_results.pack(side="top", pady=10)


            elif scan_type == "XMAS":
                XMASScan = PortScanner.Port_Scanner(self.ip, self.ports)
                scan_complete = XMASScan.XMASscan()
                display = "\n".join(scan_complete)
                self.results = ctk.CTkLabel(master=self.results_frm, text="Scan Results --- XMAS", text_color="black")
                self.results.pack(side="top", pady=10)

                self.Shw_results = ctk.CTkLabel(master=self.results_frm, text=display, text_color="black")
                self.Shw_results.pack(side="top", pady=10)

            elif scan_type == "Null":
                NullScan = PortScanner.Port_Scanner(self.ip, self.ports)
                scan_complete = NullScan.Nullscan()
                display = "\n".join(scan_complete)
                self.results = ctk.CTkLabel(master=self.results_frm, text="Scan Results --- Null", text_color="black")
                self.results.pack(side="top", pady=10)

                self.Shw_results = ctk.CTkLabel(master=self.results_frm, text=display, text_color="black")
                self.Shw_results.pack(side="top", pady=10)

            

        scan_choice = ctk.CTkComboBox(master=self.scan_frm, state="readonly", values=["TCP", "UDP", "SYN", "FIN", "XMAS", "Null"], dropdown_hover_color="dark grey", text_color="light green", command=scan_choice)
        scan_choice.set("---Select Scan Type---")
        scan_choice.pack(anchor="center", pady=10)

        
        self.results_frm.pack(anchor="center", pady=10)
        #---- clear results button------------------
        def clear_results():
            for widget in self.results_frm.winfo_children():
                widget.destroy()
                messagebox.showinfo("Info", "Results cleared")

        clearbtn = ctk.CTkButton(master=self.scan_frm, text="Clear Results", hover_color="dark grey", command=clear_results)
        clearbtn.pack(anchor="center", pady=5)

        #--save results button------------------
        def save_results():
            Log = PortScanner.Port_Scanner(self.ip, self.ports)
            Log.log(self.Shw_results.cget("text")) #cget takes text from label -- help from geeksforgeeks
            messagebox.showinfo("Info", "Results saved to scan_log.txt")
            self.Shw_results.configure(text="Results saved to scan_log.txt")

        save_btn = ctk.CTkButton(master=self.scan_frm, text="Save Results", hover_color="dark grey", command=save_results)
        save_btn.pack(anchor="center", pady=5)
        
        

    

            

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
                self.configure(fg_color="teal")

            else:
                ctk.set_appearance_mode("light")
                self.configure(fg_color="sea green")
                
                
        theme_lbl = ctk.CTkLabel(master=scroll_frm, text="Select Theme")
        theme_lbl.pack(side="left", pady=10)

        theme_cb = ctk.CTkComboBox(master=scroll_frm, state="readonly", values=["Dark", "Light"], dropdown_hover_color="dark grey", command=theme_change)
        theme_cb.set("Dark")
        theme_cb.pack(side="left", pady=10)

        #change font size -------------------
        

        
        settings.mainloop()
    def scan_detection(self):

        self.scan_detectionbtn.configure(state="disabled")
        
        self.scandection = scan_detection_v2.ScanDetection()
        self.scandection.mainloop()

         

        
    def history(self):
            hst = ctk.CTkToplevel(root)
            hst.title("History")
            hst.geometry("800x600") 
            hst.resizable(False, False)

            

            scroll_frm1 = ctk.CTkScrollableFrame(master=hst, bg_color="dark grey")
            scroll_frm1.pack(expand=True, fill="both")

            hst_lbl = ctk.CTkLabel(master=scroll_frm1, text="Scan History -- Encrypted", text_color="lime green")
            hst_lbl.pack(anchor="n", pady=10)
#tspmo 
            def display():
                
                with open("scan_log.txt", "r") as read_file:
                    lines = read_file.readlines()
                    for line in lines:
                        #show the encrypted text in the scrollable frame
                        Enc_data = line.strip()
                        decrypt_data = PortScanner.Port_Scanner.decrypt(Enc_data) #decrypt the data using the decrypt function from PortScanner.py

                        hst_lbl2 = ctk.CTkLabel(master=scroll_frm1, text=decrypt_data, text_color="red")
                        hst_lbl2.pack(anchor="center", pady=10)

                        display_enc.configure(state="disabled")
                '''
                scanner = PortScanner.Port_Scanner("localhost", [])
                with open("scan_log.txt", "r") as log_file:
                   lines = log_file.readlines()
                   for line in lines:
                       if line.strip():
                           decrypted_line = scanner.decrypt(line.strip()) #decrypt the data using the decrypt function from PortScanner.py
                           hst_lbl2 = ctk.CTkLabel(master=scroll_frm1, text=decrypted_line, text_color="red")
                           hst_lbl2.pack(anchor="center", pady=10)'''

        
            display_enc = ctk.CTkButton(master=scroll_frm1, text="Display  Scan History", command=display, hover_color="dark grey")
            display_enc.pack(anchor="center", pady=10)
           
            hst.mainloop()
                    
   
    
if __name__ == "__main__":
    root = App()
    root.Home()
    root.mainloop()


        