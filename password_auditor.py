#!/usr/bin/env python3
"""Password Security Auditor - Author: Oladayo Suara"""

import argparse
import math
import secrets
import string
import re

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class Fore:
        GREEN = CYAN = RED = YELLOW = WHITE = ""
    class Style:
        RESET_ALL = ""

class PasswordAuditor:
    def __init__(self):
        self.common_passwords = ['password', '123456', 'qwerty', 'abc123', 'admin']
    
    def analyze(self, password):
        results = {
            'password': password,
            'length': len(password),
            'entropy': self.calculate_entropy(password),
            'score': 0,
            'weaknesses': [],
            'strengths': []
        }
        
        # Check character types
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(not c.isalnum() for c in password)
        char_types = sum([has_lower, has_upper, has_digit, has_symbol])
        
        # Calculate score
        score = 0
        if len(password) >= 16:
            score += 3
            results['strengths'].append('Excellent length')
        elif len(password) >= 12:
            score += 2
            results['strengths'].append('Good length')
        elif len(password) < 8:
            results['weaknesses'].append('Too short')
        
        score += char_types
        
        if char_types == 4:
            results['strengths'].append('Uses all character types')
        elif char_types < 3:
            results['weaknesses'].append('Limited character variety')
        
        # Check common passwords
        if password.lower() in self.common_passwords:
            score -= 3
            results['weaknesses'].append('Common password (CRITICAL)')
        
        # Check patterns
        if re.search(r'123|234|345|456', password):
            results['weaknesses'].append('Sequential numbers')
            score -= 1
        if re.search(r'password|admin', password, re.I):
            results['weaknesses'].append('Contains common word')
            score -= 1
        
        results['score'] = max(0, min(10, score))
        return results
    
    def calculate_entropy(self, password):
        char_set = 0
        if any(c.islower() for c in password):
            char_set += 26
        if any(c.isupper() for c in password):
            char_set += 26
        if any(c.isdigit() for c in password):
            char_set += 10
        if any(not c.isalnum() for c in password):
            char_set += 32
        
        if char_set == 0:
            return 0
        
        return round(len(password) * math.log2(char_set), 2)
    
    def generate_password(self, length=16):
        chars = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(chars) for _ in range(length))
    
    def print_analysis(self, results):
        print(f"\n{Fore.YELLOW}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}PASSWORD SECURITY ANALYSIS{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'='*60}{Style.RESET_ALL}\n")
        
        score = results['score']
        if score >= 8:
            rating = f"{Fore.GREEN}STRONG{Style.RESET_ALL}"
        elif score >= 5:
            rating = f"{Fore.YELLOW}MODERATE{Style.RESET_ALL}"
        else:
            rating = f"{Fore.RED}WEAK{Style.RESET_ALL}"
        
        print(f"Overall Score: {score}/10 ({rating})\n")
        print(f"Length: {results['length']} characters")
        print(f"Entropy: {results['entropy']} bits")
        
        if results['strengths']:
            print(f"\n{Fore.GREEN}Strengths:{Style.RESET_ALL}")
            for s in results['strengths']:
                print(f"  + {s}")
        
        if results['weaknesses']:
            print(f"\n{Fore.RED}Weaknesses:{Style.RESET_ALL}")
            for w in results['weaknesses']:
                print(f"  - {w}")
        
        print(f"\n{Fore.YELLOW}{'='*60}{Style.RESET_ALL}\n")

def main():
    parser = argparse.ArgumentParser(description='Password Security Auditor')
    parser.add_argument('-p', '--password', help='Password to analyze')
    parser.add_argument('--generate', action='store_true', help='Generate strong password')
    parser.add_argument('-l', '--length', type=int, default=16, help='Password length')
    
    args = parser.parse_args()
    auditor = PasswordAuditor()
    
    if args.generate:
        pwd = auditor.generate_password(args.length)
        print(f"\n{Fore.GREEN}Generated Password: {pwd}{Style.RESET_ALL}")
        results = auditor.analyze(pwd)
        auditor.print_analysis(results)
    elif args.password:
        results = auditor.analyze(args.password)
        auditor.print_analysis(results)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
