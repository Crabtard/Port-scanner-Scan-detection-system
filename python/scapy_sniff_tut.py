from scapy.all import *
import datetime


time = datetime.datetime.now() #gets the current time


def PacketCapture(PACKET): #make it so IP address is user inputted and only captures packets from that IP address
    
    run = True #make a button to make run false so that the user can stop sniffing network :)
    
    if IP in PACKET:
           # i += 1
           # print(f"Packet {i}:")
            src_IP = PACKET[IP].src
            dest_IP = PACKET[IP].dst       
            src_MAC = PACKET[Ether].src
            dest_MAC = PACKET[Ether].dst
            
            
            #print(f"Source IP: {src_IP} | Destination IP: {dest_IP}")
           # print(f"Source MAC: {src_MAC} | Destination MAC: {dest_MAC}")

            #tcp packet
            if PACKET.haslayer(TCP):
                
                src_port = PACKET[TCP].sport
                dest_port = PACKET[TCP].dport
                getFlags = PACKET[TCP].flags #get the flags of the TCP packet
                

                print(f"TCP Packet: {src_IP} -> {dest_IP} | {src_MAC} -> {dest_MAC} | {src_port} -> {dest_port} | Flags: {getFlags} ") 

            #udp packet
            elif PACKET.haslayer(UDP):
                src_port = PACKET[UDP].sport
                dest_port = PACKET[UDP].dport
                print(f"UDP Packet: {src_IP} -> {dest_IP} | {src_MAC} -> {dest_MAC} |  {src_port} -> {dest_port}")
            
            #ICMP 
            elif PACKET.haslayer(ICMP): #display ICMP TYPE + CODE
                ICMP_type = PACKET[ICMP].type
                ICMP_code = PACKET[ICMP].code
                print(f"ICMP Packet: {src_IP} -> {dest_IP} | {src_MAC} -> {dest_MAC} | Type: {ICMP_type} | Code: {ICMP_code}")
    
       #make it so it can stop when a user presses a button / run = False or something 

                
if __name__ == "__main__":
    target = "192.168.4.1"
   
    #count is 200 for testing purposes, store is 0 so it doesnt store the packets in memory yet
    sniff(prn=PacketCapture, count=200, store=0) #sniffs packets and calls the PacketCapture function to process each packet 
    #sniff(prn=PacketCapture, store=0)