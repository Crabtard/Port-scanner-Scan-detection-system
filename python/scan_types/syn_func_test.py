from scapy.all import *
import time




def syn_func_test(target_ip, target_port):
    # target_ip = whatever the users input"
    for port in target_port:

        packet = IP(dst=target_ip)/TCP(dport=port, flags="S")
        response = sr1(packet, timeout=1, verbose=1)  # sr1==function to send a packet and receive a response

        if response is None:
            print(f"Port {port} is filtered")

        elif response.haslayer(TCP):
            if response.getlayer(TCP).flags == 0x12: #0x12 (18) == flag for SYN/ACK
                send_rst = sr(IP(dst=target_ip)/TCP(dport=port, flags="R"), timeout=1, verbose=1) #closes the connection so it doesnt complete 3 way hanshake
                print(f"Port {port} is open")


            elif response.getlayer(TCP).flags == 0x14: #0x14 (20) == flag for RST
                print(f"Port {port} is closed")

        elif response.haslayer(ICMP):
            if response.getlayer(ICMP).type == 3 and response.getlayer(ICMP).code in [0, 1, 2, 3, 9, 10, 13]: #icmp typ 3 = destination unreachable 
                print(f"Port {port} is filtered")



if __name__ == "__main__":
    target_ip = "192.168.4.1"
    target_port = [80]
    syn_func_test(target_ip, target_port)
    print("Scan complete")