# 🚀 Step-by-Step Guide: Building Your Python Security Tools Project

**For:** Oladayo Suara  
**Time Required:** 3-4 hours for setup + testing  
**Difficulty:** Beginner-Friendly

---

## 📋 What You're Building

A professional security toolkit with 3 core tools (we'll add 5 more later):
1. **Port Scanner** - Network reconnaissance
2. **IOC Checker** - Threat intelligence
3. **Password Auditor** - Security analysis

This will be a complete GitHub project that demonstrates real SOC analyst skills.

---

## ⚡ PHASE 1: Setup (30 minutes)

### Step 1: Create GitHub Repository (5 mins)

1. Go to https://github.com/new
2. Repository name: `python-security-tools`
3. Description: `Collection of Python security tools for threat intelligence and SOC operations`
4. ✅ Public
5. ✅ Add README (we'll replace it)
6. ✅ Add .gitignore (Python template)
7. ✅ Choose MIT License
8. Click "Create repository"

### Step 2: Clone to Your Computer (2 mins)

Open terminal/command prompt:

```bash
# Navigate to where you want the project
cd Documents  # or wherever you keep projects

# Clone your new repo
git clone https://github.com/DY-CB/python-security-tools.git
cd python-security-tools
```

### Step 3: Set Up Python Environment (10 mins)

```bash
# Check Python version (need 3.8+)
python --version

# If you don't have Python 3.8+, download from python.org

# Create virtual environment (RECOMMENDED)
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# You should see (venv) in your terminal now
```

### Step 4: Get the Tool Files (5 mins)

I've created all the files for you. You have two options:

**Option A: Download from this chat**
- Download all the files I created (they're in your outputs folder)
- Copy them into your `python-security-tools` folder

**Option B: I'll guide you to create them** (recommended for learning)
- We'll create each file together
- You'll understand what every line does

**Which option do you prefer?** (We'll continue with whichever you choose)

### Step 5: Install Dependencies (5 mins)

```bash
# Make sure you're in the python-security-tools folder
# and your virtual environment is active (venv)

# Install required packages
pip install -r requirements.txt

# Should install: requests, colorama, tabulate
```

---

## ⚡ PHASE 2: Testing Your Tools (45 minutes)

### Test 1: Port Scanner (15 mins)

```bash
# Basic scan
python port_scanner.py -t scanme.nmap.org -p 80,443,22

# Expected output:
# [+] Starting port scan on scanme.nmap.org
# [+] Port    22/tcp  SSH
# [+] Port    80/tcp  HTTP
# [+] Scan completed in X seconds
```

**What to check:**
- ✅ No errors
- ✅ Finds some open ports
- ✅ Shows colored output
- ✅ Completes without crashing

**If you get errors:**
- Check Python version
- Make sure colorama is installed: `pip install colorama`
- Try a different target: `python port_scanner.py -t 8.8.8.8 -p 80,443`

### Test 2: Password Auditor (15 mins)

```bash
# Test a weak password
python password_auditor.py -p "password123"

# Expected output:
# Overall Score: 2/10 (WEAK)
# Weaknesses:
#   • Too short
#   • Found in common password list
#   • Common word: password
```

```bash
# Test a strong password
python password_auditor.py -p "Xk9$mP2@qL7^wR5&"

# Expected output:
# Overall Score: 9/10 (STRONG)
# Strengths:
#   • Excellent length
#   • Uses all character types
#   • High entropy
```

```bash
# Generate a strong password
python password_auditor.py --generate -l 20

# It will generate and analyze a random strong password
```

**What to check:**
- ✅ Weak passwords score low
- ✅ Strong passwords score high
- ✅ Recommendations make sense

### Test 3: IOC Checker (15 mins)

**First, set up API keys (OPTIONAL but recommended):**

1. Sign up for free VirusTotal API: https://www.virustotal.com/gui/join-us
2. Copy your API key
3. Create `config.json`:

```json
{
    "virustotal_api_key": "paste-your-key-here",
    "abuseipdb_api_key": "",
    "shodan_api_key": ""
}
```

**Test without API keys:**
```bash
# Check a known malicious IP
python ioc_checker.py -i 185.220.101.1

# Will work but with limited info
```

**Test with API keys:**
```bash
# Check IP
python ioc_checker.py -i 8.8.8.8

# Check domain
python ioc_checker.py -d google.com

# Check hash
python ioc_checker.py -h 44d88612fea8a8f36de82e1278abb02f
```

**What to check:**
- ✅ Can run without API keys
- ✅ With API keys, gets detailed threat intel
- ✅ Clear output with color coding

---

## ⚡ PHASE 3: Documentation & Screenshots (60 minutes)

### Step 1: Take Screenshots (20 mins)

Run each tool and take screenshots:

1. **Port Scanner:**
   ```bash
   python port_scanner.py -t scanme.nmap.org -p 1-100
   ```
   Screenshot the output

2. **Password Auditor:**
   ```bash
   python password_auditor.py -p "WeakPass123"
   python password_auditor.py -p "Str0ng!P@ssw0rd#2024"
   ```
   Screenshot both analyses

3. **IOC Checker:**
   ```bash
   python ioc_checker.py -i 8.8.8.8
   ```
   Screenshot the results

**Save screenshots as:**
- `screenshots/port_scanner_demo.png`
- `screenshots/password_weak.png`
- `screenshots/password_strong.png`
- `screenshots/ioc_checker_demo.png`

### Step 2: Create/Update README (30 mins)

Copy the README.md I created for you, or use this template:

```markdown
# 🔐 Python Security Tools

Professional security toolkit for SOC operations and threat intelligence.

## Tools Included

1. **Port Scanner** - Multi-threaded network reconnaissance
2. **IOC Checker** - Verify IPs, domains, hashes against threat intel
3. **Password Auditor** - Comprehensive password strength analysis

## Quick Start

\`\`\`bash
git clone https://github.com/DY-CB/python-security-tools.git
cd python-security-tools
pip install -r requirements.txt
python port_scanner.py -t scanme.nmap.org -p 80,443
\`\`\`

[Full documentation in README.md]

## Author
Oladayo Suara - [LinkedIn](https://linkedin.com/in/oladayosuara)
```

### Step 3: Add Example Files (10 mins)

Create `examples/` folder with sample data:

**examples/ioc_list.txt:**
```
# Sample IOCs for testing
8.8.8.8
185.220.101.1
google.com
malicious-test-site.com
```

**examples/passwords.txt:**
```
password123
MyP@ssw0rd!
Xk9$mP2@qL7^wR5&
```

---

## ⚡ PHASE 4: Push to GitHub (15 minutes)

### Step 1: Stage Your Files

```bash
# Check what's changed
git status

# Add all files
git add .

# Check again
git status
# Should show all your new files in green
```

### Step 2: Commit Your Work

```bash
git commit -m "Initial commit: Add port scanner, IOC checker, and password auditor"

# You should see a summary of files added
```

### Step 3: Push to GitHub

```bash
git push origin main

# Enter your GitHub credentials if asked
```

### Step 4: Verify on GitHub

1. Go to https://github.com/DY-CB/python-security-tools
2. You should see:
   - ✅ All your Python files
   - ✅ README.md displaying nicely
   - ✅ requirements.txt
   - ✅ Screenshots folder (if you added it)

---

## ⚡ PHASE 5: Testing & Refinement (30 minutes)

### Test Everything Again

1. **Clone your repo fresh:**
   ```bash
   cd ..
   git clone https://github.com/DY-CB/python-security-tools.git test-clone
   cd test-clone
   ```

2. **Follow your own README:**
   - Install dependencies
   - Run each tool
   - Make sure instructions work

3. **Fix any issues:**
   ```bash
   # Make changes
   git add .
   git commit -m "Fix: Updated installation instructions"
   git push
   ```

### Add Project to Profile

1. Pin the repository on your GitHub profile:
   - Go to https://github.com/DY-CB
   - Click "Customize your pins"
   - Select `python-security-tools`

2. Update your profile README to mention it

---

## 🎯 Success Checklist

Before considering this project "complete":

- [ ] All 3 tools run without errors
- [ ] README is clear and professional
- [ ] Screenshots are included
- [ ] requirements.txt works
- [ ] Code has comments
- [ ] Project is on GitHub
- [ ] Repository is pinned on your profile
- [ ] Fresh clone and install works

---

## 💡 Next Steps (Add More Tools)

Once the core 3 tools are solid, we'll add:

Week 2:
- [ ] Security Log Analyzer
- [ ] Phishing Email Analyzer

Week 3:
- [ ] Alert Generator
- [ ] Vulnerability Scanner
- [ ] Threat Intel Aggregator

---

## 🆘 Troubleshooting

**"Python not found"**
- Install Python 3.8+ from python.org
- Make sure it's added to PATH

**"pip not found"**
- `python -m pip install --upgrade pip`

**"ModuleNotFoundError: colorama"**
- `pip install colorama requests tabulate`

**"Permission denied" on port scanner**
- Some networks block port scanning
- Try scanning scanme.nmap.org (it's designed for testing)
- Use VirtualBox VM for local testing

**Git push fails**
- Make sure you're logged into GitHub
- Try: `git config --global user.name "Your Name"`
- Try: `git config --global user.email "your.email@example.com"`

---

## 📞 What to Do Next

1. **RIGHT NOW:** Tell me which option you prefer:
   - **Option A:** I'll guide you through creating each file step-by-step
   - **Option B:** Download the files I created and we test them together

2. **THEN:** We'll test everything works

3. **FINALLY:** Push to GitHub and make it look amazing

**Ready to start? Which option do you want to do?** 🚀
