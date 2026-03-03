#!/usr/bin/env python3
"""
Advanced Port Scanner
Author: Oladayo Suara
"""

import socket
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False
    class Fore:
        GREEN = CYAN = RED = YELLOW = ""
    class Style:
        RESET_ALL = ""

class PortScanner:
    def __init__(self, target, ports, threads=50, timeout=1):
        self.target = target
        self.ports = ports
        self.threads = threads
        self.timeout = timeout
        self.open_ports = []
        
    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, port))
            
            if result == 0:
                service = self.get_service_name(port)
                port_info = {
                    'port': port,
                    'state': 'open',
                    'service': service
                }
                sock.close()
                return port_info
            
            sock.close()
            return None
            
        except:
            return None
    
    def get_service_name(self, port):
        common_ports = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP',
            53: 'DNS', 80: 'HTTP', 110: 'POP3', 143: 'IMAP',
            443: 'HTTPS', 445: 'SMB', 3306: 'MySQL', 3389: 'RDP',
            5432: 'PostgreSQL', 8080: 'HTTP-Alt'
        }
        return common_ports.get(port, 'Unknown')
    
    def scan(self):
        print(f"{Fore.CYAN}[+] Starting port scan on {self.target}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[+] Scanning {len(self.ports)} ports{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
        
        start_time = datetime.now()
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            future_to_port = {executor.submit(self.scan_port, port): port for port in self.ports}
            
            for future in as_completed(future_to_port):
                result = future.result()
                if result:
                    self.open_ports.append(result)
                    self.print_port_info(result)
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[+] Scan completed in {duration:.2f} seconds{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[+] Found {len(self.open_ports)} open ports{Style.RESET_ALL}")
        
        return self.open_ports
    
    def print_port_info(self, port_info):
        port = port_info['port']
        service = port_info['service']
        print(f"{Fore.GREEN}[+] Port {port:5d}/tcp  {service:15s}{Style.RESET_ALL}")

def parse_ports(port_string):
    if port_string.lower() == 'top100':
        return list(range(1, 101))
    elif '-' in port_string:
        start, end = map(int, port_string.split('-'))
        return list(range(start, end + 1))
    elif ',' in port_string:
        return [int(p.strip()) for p in port_string.split(',')]
    else:
        return [int(port_string)]

def main():
    parser = argparse.ArgumentParser(description='Advanced Port Scanner')
    parser.add_argument('-t', '--target', required=True, help='Target IP or hostname')
    parser.add_argument('-p', '--ports', default='top100', help='Ports to scan')
    parser.add_argument('--threads', type=int, default=50, help='Number of threads')
    
    args = parser.parse_args()
    
    try:
        ports = parse_ports(args.ports)
    except ValueError:
        print(f"{Fore.RED}[-] Invalid port specification{Style.RESET_ALL}")
        sys.exit(1)
    
    scanner = PortScanner(target=args.target, ports=ports, threads=args.threads)
    scanner.scan()

if __name__ == '__main__':
    main()
