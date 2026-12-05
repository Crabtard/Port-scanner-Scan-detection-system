
import socket


class PortScanner:
    def __init__(self, ip):
        self.ip = ip
        self.open_ports = []


    def scan_ips(self, starting_ip, ending_ip):
        for port in range(starting_ip, ending_ip + 1):
            print(f'scanning {port} ...')

            if self.is_open(port):
                self.open_ports.append(port)



    def is_open(self, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)#AF_INET == ipv4 //  SOCK_STREAM =+= tcp // SOCK_DGRAM == UDP
        exit_code = s.connect_ex((self.ip, port))
        s.close()
        if exit_code == 0:
            print("OPen")
            return True

        else:
            print("closed")
            return False

    def Write(self):
        with open("open_ports", "a") as f:
            for port in self.open_ports:
                print(port)
                f.write(str(port))




    
def main():
    ip = '1.1.1.1' #cloudfare dns server
    start = int(input("Enter start port"))
    End = int(input("Enter end port"))

    Scanner = PortScanner(ip)
    Scanner.scan_ips(start, End)

    Scanner.Write()




if __name__ == '__main__':
    main()
    


