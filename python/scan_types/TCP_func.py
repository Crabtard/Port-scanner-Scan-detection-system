from scapy.all import *
import time
import socket




def syn_func_test(target_ip, target_port):
    # target_ip = whatever the users input"
    for port in target_port:

        packet = IP(dst=target_ip)/TCP(dport=port, flags="S")
        response = sr1(packet, timeout=2, verbose=0)  # sr1==function to send a packet and receive a response

        if response is None:
            print(f"Port {port} is filtered")

        elif response.haslayer(TCP):
            if response.getlayer(TCP).flags == 0x12: #0x12 (18) == flag for SYN/ACK
                #different to syn as ACK flag will be sent to complete 3 way handhake
                sr(IP(dst=target_ip)/TCP(dport=port, flags="A"), timeout=2, verbose=0)
                sr(IP(dst=target_ip)/TCP(dport=port, flags="R"), timeout=2, verbose=0) #closes the connection so it doesnt complete 3 way hanshake
                
                print(f"Port {port} is open")
                print(response[TCP].window) #different window sizes indicate what OS is running on the targeted port
                
               

            elif response.getlayer(TCP).flags == 0x14: #0x14 (20) == flag for RST
                print(f"Port {port} is closed")

        elif response.haslayer(ICMP):
            if response.getlayer(ICMP).type == 3 and response.getlayer(ICMP).code in [0, 1, 2, 3, 9, 10, 13]: #icmp typ 3 = destination unreachable 
                print(f"Port {port} is filtered")





if __name__ == "__main__":
    target_ip = "www.bwapp.com"
    target_port = [80, 443, 21, 22, 23, 25, 53, 110, 135, 139, 143, 445, 993, 995, 1723, 3306, 3389, 5900, 8080, 5353]
    syn_func_test(target_ip, target_port)
    print("Scan complete")

        