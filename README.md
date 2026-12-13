# Python Security Tools

Small Python utilities for practising security analysis and automation. The repository contains three standalone scripts.

| Script | Purpose |
| --- | --- |
| [IOC checker](ioc_checker.py) | Runs basic checks on IP addresses, domains and file hashes. The current script does not perform a VirusTotal or AbuseIPDB reputation lookup. |
| [Password auditor](password_auditor.py) | Applies local length, character and common-pattern checks. Use sample inputs when experimenting with the CLI. |
| [Port scanner](port_scanner.py) | Network diagnostics exercise for systems you own or have permission to test. |

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ioc_checker.py --help
python password_auditor.py --help
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. Each utility is run from the repository root. The roadmap and earlier setup notes also discuss ideas beyond the current implementation.

[MIT licence](LICENSE) · [Oladayo Suara](https://github.com/DY-CB)
