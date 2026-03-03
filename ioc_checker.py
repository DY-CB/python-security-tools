#!/usr/bin/env python3
"""
IOC Checker - Check indicators of compromise
Author: Oladayo Suara
"""

import argparse
import requests
import re
import sys
from datetime import datetime

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class Fore:
        GREEN = CYAN = RED = YELLOW = WHITE = ""
    class Style:
        RESET_ALL = ""

class IOCChecker:
    def __init__(self):
        self.results = []
    
    def check_ip(self, ip):
        print(f"\n{Fore.CYAN}[*] Checking IP: {ip}{Style.RESET_ALL}")
        
        result = {
            'ioc': ip,
            'type': 'ip',
            'timestamp': datetime.now().isoformat(),
            'checks': {}
        }
        
        # Basic checks
        result['checks']['is_private'] = self.is_private_ip(ip)
        result['checks']['is_reserved'] = self.is_reserved_ip(ip)
        result['checks']['ptr_record'] = self.get_ptr_record(ip)
        
        self.print_ip_results(result)
        return result
    
    def is_private_ip(self, ip):
        """Check if IP is in private range."""
        octets = list(map(int, ip.split('.')))
        
        # Private ranges
        if octets[0] == 10:
            return True
        if octets[0] == 172 and 16 <= octets[1] <= 31:
            return True
        if octets[0] == 192 and octets[1] == 168:
            return True
        if octets[0] == 127:
            return True
        
        return False
    
    def is_reserved_ip(self, ip):
        """Check if IP is in reserved range."""
        first_octet = int(ip.split('.')[0])
        return first_octet in [0, 224, 240]
    
    def get_ptr_record(self, ip):
        """Get PTR (reverse DNS) record."""
        try:
            import socket
            hostname = socket.gethostbyaddr(ip)[0]
            return hostname
        except:
            return None
    
    def check_domain(self, domain):
        """Check domain."""
        print(f"\n{Fore.CYAN}[*] Checking Domain: {domain}{Style.RESET_ALL}")
        
        result = {
            'ioc': domain,
            'type': 'domain',
            'timestamp': datetime.now().isoformat(),
            'checks': {}
        }
        
        result['checks']['tld'] = domain.split('.')[-1] if '.' in domain else None
        result['checks']['suspicious_tld'] = domain.split('.')[-1] in ['tk', 'ml', 'ga', 'cf', 'gq']
        result['checks']['length'] = len(domain)
        result['checks']['has_numbers'] = any(char.isdigit() for char in domain)
        
        self.print_domain_results(result)
        return result
    
    def check_hash(self, file_hash):
        """Check file hash."""
        print(f"\n{Fore.CYAN}[*] Checking Hash: {file_hash}{Style.RESET_ALL}")
        
        hash_type = self.identify_hash_type(file_hash)
        
        result = {
            'ioc': file_hash,
            'type': f'hash_{hash_type}',
            'timestamp': datetime.now().isoformat(),
            'checks': {}
        }
        
        result['checks']['hash_type'] = hash_type
        
        self.print_hash_results(result)
        return result
    
    def identify_hash_type(self, hash_string):
        """Identify hash algorithm."""
        length = len(hash_string)
        hash_types = {
            32: 'MD5',
            40: 'SHA1',
            64: 'SHA256',
            128: 'SHA512'
        }
        return hash_types.get(length, 'Unknown')
    
    def print_ip_results(self, result):
        """Print IP results."""
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}IP Address Analysis: {result['ioc']}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        
        checks = result['checks']
        
        if checks['is_private']:
            print(f"  {Fore.YELLOW}⚠️  Private IP address{Style.RESET_ALL}")
        elif checks['is_reserved']:
            print(f"  {Fore.YELLOW}⚠️  Reserved IP address{Style.RESET_ALL}")
        else:
            print(f"  {Fore.GREEN}✓ Public IP address{Style.RESET_ALL}")
        
        if checks['ptr_record']:
            print(f"  PTR Record: {checks['ptr_record']}")
        else:
            print(f"  PTR Record: None")
        
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}\n")
    
    def print_domain_results(self, result):
        """Print domain results."""
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Domain Analysis: {result['ioc']}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        
        checks = result['checks']
        
        if checks['suspicious_tld']:
            print(f"  {Fore.YELLOW}⚠️  Suspicious TLD: .{checks['tld']}{Style.RESET_ALL}")
        else:
            print(f"  TLD: .{checks['tld']}")
        
        print(f"  Domain Length: {checks['length']}")
        print(f"  Contains Numbers: {checks['has_numbers']}")
        
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}\n")
    
    def print_hash_results(self, result):
        """Print hash results."""
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Hash Analysis: {result['ioc']}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        
        print(f"  Hash Type: {result['checks']['hash_type']}")
        print(f"  {Fore.CYAN}Note: Connect VirusTotal API for threat intel{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}\n")
    
    def is_ip(self, string):
        """Check if string is IP."""
        pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
        return bool(re.match(pattern, string))
    
    def is_domain(self, string):
        """Check if string is domain."""
        pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z]{2,})+$'
        return bool(re.match(pattern, string))
    
    def is_hash(self, string):
        """Check if string is hash."""
        return len(string) in [32, 40, 64, 128] and all(c in '0123456789abcdefABCDEF' for c in string)

def main():
    parser = argparse.ArgumentParser(description='IOC Checker - Verify indicators of compromise')
    parser.add_argument('-i', '--ip', help='Check IP address')
    parser.add_argument('-d', '--domain', help='Check domain')
    parser.add_argument('-H', '--hash', help='Check file hash')
    
    args = parser.parse_args()
    
    checker = IOCChecker()
    
    if args.ip:
        checker.check_ip(args.ip)
    elif args.domain:
        checker.check_domain(args.domain)
    elif args.hash:
        checker.check_hash(args.hash)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
