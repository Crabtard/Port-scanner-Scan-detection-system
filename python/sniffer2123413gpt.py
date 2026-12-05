import threading
import customtkinter as ctk
from tkinter import messagebox
from scapy.all import sniff, IP, TCP, UDP, ICMP

class PacketSnifferApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("CustomTkinter Packet Sniffer")
        self.geometry("750x500")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.stop_sniffing_flag = False

        self.ip_label = ctk.CTkLabel(self, text="Enter IP Address to Filter:")
        self.ip_label.pack(pady=(20, 5))

        self.ip_entry = ctk.CTkEntry(self, width=300, placeholder_text="e.g. 192.168.1.1")
        self.ip_entry.pack(pady=5)

        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.pack(pady=10)

        self.start_btn = ctk.CTkButton(self.button_frame, text="Start Sniffing", command=self.start_sniffing)
        self.start_btn.pack(side="left", padx=10)

        self.stop_btn = ctk.CTkButton(self.button_frame, text="Stop Sniffing", command=self.stop_sniffing, state="disabled")
        self.stop_btn.pack(side="left", padx=10)

        self.output_box = ctk.CTkTextbox(self, width=700, height=300, wrap="word")
        self.output_box.pack(pady=15)
        self.output_box.configure(state="disabled")

    def log_output(self, text):
        self.output_box.configure(state="normal")
        self.output_box.insert("end", text + "\n")
        self.output_box.see("end")
        self.output_box.configure(state="disabled")

    def start_sniffing(self):
        ip = self.ip_entry.get().strip()
        if not ip:
            messagebox.showerror("Error", "Please enter an IP address.")
            return

        self.start_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")
        self.stop_sniffing_flag = False
        self.log_output("Sniffing started...")

        threading.Thread(target=self.sniff_packets, args=(ip,), daemon=True).start()

    def stop_sniffing(self):
        self.stop_sniffing_flag = True
        self.log_output("Stopping sniffing...")

    def sniff_packets(self, ip):
        def process_packet(pkt):
            if self.stop_sniffing_flag:
                return True

            if pkt.haslayer(IP) and (pkt[IP].src == ip or pkt[IP].dst == ip):
                src = pkt[IP].src
                dst = pkt[IP].dst
                proto = ""
                details = ""

                if pkt.haslayer(TCP):
                    proto = "TCP"
                    details = f"{pkt[TCP].sport} -> {pkt[TCP].dport}, Flags: {pkt[TCP].flags}"
                elif pkt.haslayer(UDP):
                    proto = "UDP"
                    details = f"{pkt[UDP].sport} -> {pkt[UDP].dport}"
                elif pkt.haslayer(ICMP):
                    proto = "ICMP"
                    details = f"Type: {pkt[ICMP].type}, Code: {pkt[ICMP].code}"

                log = f"[{proto}] {src} -> {dst} | {details}"
                self.log_output(log)

        sniff(filter=f"host {ip}", prn=process_packet, store=0, stop_filter=lambda x: self.stop_sniffing_flag)

        self.start_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")
        self.log_output("Sniffing stopped.")

if __name__ == "__main__":
    app = PacketSnifferApp()
    app.mainloop()