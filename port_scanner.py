from colorama import Fore, Back, init, Style
from datetime import datetime
import os
from time import sleep
from tqdm import tqdm
import socket
import ipaddress

init()

open_port = []

PORT_SCANNER_RESULT_PATH = "results\\port_scanner_results"

# port scanner using sockets
def port_scanner(ip, start_point, end_point):
    # ipv4 or ipv6
    ip_obj = ipaddress.ip_address(ip)
    family = socket.AF_INET if ip_obj.version == 4 else socket.AF_INET6
    # connect socket
    s = socket.socket(family, socket.SOCK_STREAM)
    with tqdm(total=(end_point - start_point + 1), desc="Scanning") as pbar:
        for port in range(start_point, end_point + 1):
            try:
                s.settimeout(0.5)
                s.connect((ip, port))
            except:
                # do nothing if closed
                pass
            else:
                # add to list if open
                open_port.append(port)
            finally:
                s.close()
                pbar.update(1)

def start_scan():
    # get ip and port start and end point and run the scanner only if its valid
    while True:
        ip = input("Enter ip address: ").strip()
        try:
            ipaddress.ip_address(ip)
            print(Fore.GREEN + f"{ip} is a valid ip address ")
            print(Style.RESET_ALL)
            break
        except:
            pass

    while True:
        start_port = int(input("Enter start port: "))
        end_port = int(input("Enter end port: "))
        if 0 <= start_port <= 65535 and 0 <= end_port <= 65535 and start_port <= end_port:
            break

    port_scanner(ip, start_port, end_port)

    if open_port:
        for port in open_port:
            print(Fore.GREEN + f" {ip}  :  {port} open")
        print(Style.RESET_ALL)
        print("")
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"scanner_results-{timestamp}"
        filepath = os.path.join(PORT_SCANNER_RESULT_PATH, filename+".txt")
        with open(filepath, "w") as f:
            f.writelines(f"{ip} : {port} is open \n" for port in open_port)
    else:
        print(Fore.RED + "no open port")
        print(Style.RESET_ALL)