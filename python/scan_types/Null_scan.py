from scapy.all import *
import time

def Null_scan(target_ip, target_ports):
    for port in target_ports:
        packet = IP(dst=target_ip)/TCP(dport=port, flags="")
        response = sr1(packet, timeout=1, verbose=0)

        if response is None:
            print(f"Port {port} is open|filtered")

        elif response.haslayer(TCP):
            if response.getlayer(TCP).flags == 0x14: #0x14 (20) == flag for RST closes the connection
                print(f"Port {port} is closed")

        elif response.haslayer(ICMP):
            if response.getlayer(ICMP).type == 3 and response.getlayer(ICMP).code in [1, 2, 3, 9, 10, 13]: 
                print(f"Port {port} is filtered")



if __name__ == "__main__":
    target_ip = ""
    target_ports = [80, 443, 21, 22, 23, 25, 53, 110, 135, 139, 143, 445, 993, 995, 1723, 3306, 3389, 5900, 8080]
    Null_scan(target_ip, target_ports)
    print("Scan complete")
    