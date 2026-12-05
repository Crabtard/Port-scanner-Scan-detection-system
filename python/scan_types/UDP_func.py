from scapy.all import *
import time


def udp_func_test(target_ip, target_port):
    for port in target_port:
        packet = IP(dst=target_ip)/UDP(dport=port)
        response = sr1(packet, timeout=1, verbose=0)  

        if response is None: #if there is no response host might just be ignoring the packet
            print(f"Port {port} is open|filtered")

        elif response.haslayer(UDP): #any response at all == open
            print(f"Port {port} is open")

        elif response.haslayer(ICMP):
            if response.getlayer(ICMP).type == 3 and response.getlayer(ICMP).code in [0, 1, 2, 9, 10, 13]: #icmp typ 3 = destination unreachable 
                print(f"Port {port} is filtered")

            if response.getlayer(ICMP).type == 3 and response.getlayer(ICMP).code == 3: #closed port/ nmap table showed that code 3 is closed
                print(f"Port {port} is closed")


if __name__ == "__main__":
    target_ip = ""  
    target_port = [21 ,53, 67, 68, 123, 161, 162]
    udp_func_test(target_ip, target_port)

