from scapy.all import *
import datetime

class TCPscan:

    def __init__(self, target_ip, target_ports):
        self.target_ip = target_ip
        self.target_ports = target_ports
        self.Results = [] #list to store the results of the scan
    
    def log(self, log):

        time = datetime.datetime.now()
        with open("scan_log.txt", "a") as log_file:
            log_file.write(f"{time} - {log}\n")
    
    def scan(self):
        
        for port in self.target_ports:

            Packet = IP(dst=self.target_ip)/TCP(dport=port, flags="S") #creating a packt with dst ip and port and flag set to SYN
            response = sr1(Packet, timeout=1, verbose=0)  # sr1==function to send a packet and receive a response



            if response is None:
                #print(f"Port {port} is filtered")
                #self.log(response)

                result = f"Port {port} is filtered"
                print(result)

            elif response.haslayer(TCP):
                if response.getlayer(TCP).flags == 0x12:#0x12 (18) == flag for SYN/ACK
                    #ACK RST flag will be sent to complete 3 way handhake
                    sr(IP(dst=self.target_ip)/TCP(dport=port, flags="A"), timeout=1, verbose=0)
                    sr(IP(dst=self.target_ip)/TCP(dport=port, flags="R"), timeout=1, verbose=0)

                    #print(f"Port {port} is open")
                    #self.log(f"Port {port} is open")

                    result = f"Port {port} is open"
                    print(result)

                elif response.getlayer(TCP).flags == 0x14: #0x14 (20) == flag for RST
                    #print(f"Port {port} is closed")
                    #self.log(f"Port {port} is closed")

                    result = f"Port {port} is closed"
                    print(result)

            elif response.haslayer(ICMP):
                if response.getlayer(ICMP).type == 3 and response.getlayer(ICMP).code in [0, 1, 2, 3, 9, 10, 13]:
                    #print(f"Port {port} is filtered")
                    #self.log(f"Port {port} is filtered")

                    result = f"Port {port} is filtered"
                    print(result)
            self.Results.append(result)
        return self.Results
    
    
        
        
if __name__ == "__main__":
    
    target_ports = []

    target_IP = input("Enter the target IP: ")
    ports_input = input("Enter the target ports (comma-separated): ")

    for port in ports_input.split(","):
        target_ports.append(int(port.strip()))


    TCPscan(target_IP, target_ports).scan()
    #TCPscan("192.168.4.1", [80, 443, 21, 22, 23, 25, 53, 110, 135, 139, 143, 445, 993, 995, 1723, 3306, 3389, 5900, 8080, 5353]).scan()

                

                


                
