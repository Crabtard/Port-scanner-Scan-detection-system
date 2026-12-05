from csv import Sniffer
import tkinter
from scapy.all import *

import customtkinter as ctk
from tkinter import messagebox
'''
root = ctk.CTk()
root.geometry("400x600")
root.title("Packet Sniffer")
root.resizable(False, False)

root._set_appearance_mode("dark")
root.configure(fg_color="teal")

Welcome = ctk.CTkLabel(master=root, text="Scan Detector", text_color="white", font=("Arial", 20, "italic"))
Welcome.pack(anchor="center", pady=10)

lbl = ctk.CTkLabel(master=root, text="PLease enter the Local IP address of \n Server/device you would like to sniff:")
lbl.pack(pady=10)

ip_entry = ctk.CTkEntry(master=root, placeholder_text="IP Address")
ip_entry.pack(pady=5)

btn = ctk.CTkButton(master=root, text="Start", hover_color="grey")
btn.pack(pady=5)


display = ctk.CTkScrollableFrame(master=root, width=300, height=400, fg_color="white")
display.pack(fill="both", expand="true",padx=10, pady=10)


lbl = ctk.CTkLabel(master=display, text="Sniffed Packets", text_color="black")
lbl.pack(pady=5)

Results = ctk.CTkLabel(master=display, text="", text_color="black")
'''







def sniffer():
   
    print("Sniffer started")
    #input_ip = ip_entry.get()
    input_ip = input("Enter the IP address to sniff: ")
    if input_ip == "":
        messagebox.showerror("Error", "Please enter an IP address.")
        return
        
    def sniffer1(pkt):
        if pkt.haslayer(IP):
            if pkt[IP].src == input_ip or pkt[IP].dst == input_ip:
                src_ip = pkt[IP].src
                dest_ip = pkt[IP].dst
                pktload = pkt[IP].payload
                

                
                print(f"Source IP: {src_ip} | Destination IP: {dest_ip} | Packet Load: {pktload}")
                results = f"Source IP: {src_ip} | Destination IP: {dest_ip} | Packet Load: {pktload}"
                #Results.configure(text=results) 
                #Results.pack(pady=5)
                    
                if pkt.haslayer(TCP):
                    src_port = pkt[TCP].sport
                    dest_port = pkt[TCP].dport
                    flags = pkt[TCP].flags
                    print(f"TCP Packet: {src_ip} -> {dest_ip} | {src_port} -> {dest_port} | Flags: {flags}")
                        
                        
                elif pkt.haslayer(UDP):
                    src_port = pkt[UDP].sport
                    dest_port = pkt[UDP].dport
                    print(f"UDP Packet: {src_ip} -> {dest_ip} | {src_port} -> {dest_port}")
                        
                elif pkt.haslayer(ICMP):
                    icmp_type = pkt[ICMP].type
                    icmp_code = pkt[ICMP].code
                    print(f"ICMP Packet: {src_ip} -> {dest_ip} | Type: {icmp_type} | Code: {icmp_code}")

            

            
    sniff(filter=f"host {input_ip}", prn=sniffer1, store=0)
            
#btn.configure(command=sniffer)
#root.mainloop()

if __name__ == "__main__":
    sniffer()

            



        

