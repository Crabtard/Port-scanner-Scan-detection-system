import tkinter as tk
from PIL import Image

#dont forget to add tk.(whatever feature im doing so that i dont need to import it all)

class GUI:
    #button command will apper abover the __init__

    #select command for the button in frame 2 ---------------------------------------------------------------
    def select(self):
         label = tk.Label(self.frm2, text=option.get())
         label.config(bg="#f3f4e6",width=200, font=('verdana',15,'bold'),fg="#142840")
         label.pack()
    def __init__(self, master):
        #colours ------------------------------------
        bg="#00ee00"
        bgFrame="#222222"

        #text----
        Font1 = font=("verdana",12)

        self.master = master
        master.title("GUI")

        self.master.geometry('1080x720')
        self.master.maxsize(1080,720)
        self.master.minsize(720,540)
        self.master['bg']=bg    

        self.label = tk.Label(master, text="Port Scanner", bg=bg,width=200, font=('verdana',15,'bold'),fg=bgFrame)
        self.label.pack(fill=tk.X)
        

        #frame 3 put up here because it was displaying when i put it below, probably because of different packing method
        #frame 3 --------------------------------------------------------------
        self.frm3 = tk.Frame(master, bg=bgFrame, width=700)
        self.frm3.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)
        self.frm3.pack_propagate(False)

        label_frm3 = tk.Label(self.frm3, text="Output", bg=bg, font=Font1)
        label_frm3.pack(pady=20, fill=tk.X)




        #frame 1 -------------------------------------------------------------------------
        self.frm1 = tk.Frame(master, bg=bgFrame, width=400, height=200, relief=tk.RAISED)
        self.frm1.pack(anchor="w", padx=10, pady=10)
        self.frm1.pack_propagate(False) #stops frame resizing
        
        label_frm1 = tk.Label(self.frm1, text="Select Target", bg=bg, font=Font1)
        label_frm1.pack(pady=20, fill=tk.X)
        
        #frame 2 -------------------------------------------------------------------------
        self.frm2 = tk.Frame(master, bg=bgFrame, width=400, height=600, relief=tk.RAISED)
        self.frm2.pack(anchor="sw", padx=10, pady=10)
        self.frm2.pack_propagate(False)
        
        label_frm2 = tk.Label(self.frm2, text="Choose Scan Type", bg=bg, font=Font1)
        label_frm2.pack(pady=20, fill=tk.X)

        global option
        option = tk.StringVar()
        option.set("Select Technique")
        
        '''dropbox = tk.OptionMenu(self.frm2, option, "scantype1", "scantype2", "scantype3")
        dropbox.config(bg="#f3f4e6", relief=tk.RAISED, width=15)
        dropbox.pack()

        optButton = tk.Button(self.frm2, text="select", command=self.select)
        optButton.config(bg="#f3f4e6", relief=tk.RAISED, width=15)
        optButton.pack()

        ''' #comented out for screenshoot purposes


        


       


        

if __name__ == '__main__':
        root = tk.Tk() 
        gui = GUI(root)
        root.mainloop()
            
