# 🔐 Python Security Tools Collection

A comprehensive suite of Python-based security tools for threat intelligence, network analysis, log parsing, and security automation. Built to demonstrate practical cybersecurity skills for SOC and security analyst roles.

## 🎯 Project Overview

This repository contains 8 production-ready security tools that address real-world security operations challenges. Each tool is designed to be modular, well-documented, and immediately usable in security workflows.

**Author:** Oladayo Suara  
**Purpose:** Security Operations & Threat Intelligence  
**Target Use Cases:** SOC Analysis, Incident Response, Threat Hunting, Security Automation

## 🛠️ Tools Included

### 1. **IOC Checker** 🔍
Validates IPs, domains, and file hashes against multiple threat intelligence sources.
- Integrates with VirusTotal, AbuseIPDB, and AlienVault OTX
- Bulk checking capabilities
- JSON output for automation
- **Use Case:** Threat intel enrichment during incident response

### 2. **Advanced Log Parser** 📊
Parses and analyzes security logs from multiple sources (Sysmon, Apache, SSH, Windows Security).
- Pattern detection for suspicious activities
- Failed login attempt tracking
- Anomaly detection
- Statistical analysis and reporting
- **Use Case:** Log analysis and threat hunting

### 3. **Port Scanner** 🌐
Network reconnaissance tool with service detection and banner grabbing.
- Multi-threaded for performance
- Common vulnerability checks
- Service version detection
- Output in multiple formats (JSON, CSV, TXT)
- **Use Case:** Network security assessments and asset discovery

### 4. **Password Strength Analyzer** 🔑
Evaluates password security using multiple criteria and breach databases.
- Entropy calculation
- Common password detection
- Pwned Passwords API integration (Have I Been Pwned)
- Policy compliance checking
- **Use Case:** Security audits and password policy enforcement

### 5. **Hash Integrity Checker** ✅
File integrity verification using multiple hashing algorithms.
- Supports MD5, SHA-1, SHA-256, SHA-512
- Recursive directory scanning
- Baseline creation and comparison
- **Use Case:** Forensics, malware analysis, change detection

### 6. **Security Alert Aggregator** 🚨
Monitors multiple security feeds and aggregates critical alerts.
- RSS feed monitoring
- CISA alerts integration
- Custom filtering and alerting
- Email/Slack notifications
- **Use Case:** Security awareness and threat monitoring

### 7. **Simple SIEM Log Forwarder** 📡
Lightweight log collection and forwarding agent.
- Watches multiple log sources
- Sends to remote SIEM (Splunk, ELK)
- Configurable filters
- JSON formatting
- **Use Case:** Log collection and SIEM integration

### 8. **Automated Threat Intel Collector** 🤖
Gathers threat intelligence from multiple open sources.
- CVE feed monitoring
- Exploit-DB integration
- Malware hash collection
- Daily automated reports
- **Use Case:** Proactive threat intelligence gathering

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.8 or higher
python --version

# Install dependencies
pip install -r requirements.txt
```

### Installation

```bash
# Clone the repository
git clone https://github.com/DY-CB/python-security-tools.git
cd python-security-tools

# Install required packages
pip install -r requirements.txt

# Configure API keys (optional but recommended)
cp config.example.yml config.yml
# Edit config.yml with your API keys
```

## 📖 Usage Examples

### IOC Checker

```bash
# Check single IP
python tools/ioc_checker.py --ip 1.2.3.4

# Check multiple IPs from file
python tools/ioc_checker.py --file suspicious_ips.txt

# Check file hash
python tools/ioc_checker.py --hash abc123def456...
```

### Log Parser

```bash
# Parse Windows Security logs
python tools/log_parser.py --file security.evtx --type windows

# Parse with custom patterns
python tools/log_parser.py --file custom.log --pattern "failed login"
```

### Port Scanner

```bash
# Scan single host
python tools/port_scanner.py --target 192.168.1.1

# Scan with service detection
python tools/port_scanner.py --target example.com --common --banner
```

## 🎓 Skills Demonstrated

- Python 3.x proficiency with security focus
- Threat intelligence API integration
- Log analysis and pattern matching
- Network security fundamentals
- Security automation and scripting
- Error handling and input validation
- Professional code documentation

## 📄 License

MIT License - See LICENSE file for details

## 👤 Author

**Oladayo Suara**
- GitHub: [@DY-CB](https://github.com/DY-CB)
- LinkedIn: [oladayosuara](https://linkedin.com/in/oladayosuara)

---

**Tags:** `python` `security` `soc` `threat-intelligence` `automation` `cybersecurity`

