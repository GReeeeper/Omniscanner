# OmniScan: Ultimate Security Recon Suite

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

**OmniScan** is a modular, all-in-one security reconnaissance tool designed for cybersecurity students, researchers, and system administrators. It combines 10 powerful scanning modules into a single, cohesive CLI dashboard.

---

## 🚀 Key Features

OmniScan includes **10 specialized modules** to audit every layer of your target:

1.  **🌐 Network Scanner**: Multi-threaded port scanning.
2.  **🕵️ Web Scanner**: Analyze HTTP security headers.
3.  **📂 File Scanner**: Find hardcoded secrets (API keys, emails) in local files.
4.  **🔒 SSL Scanner**: Validate certificates and check expiration dates.
5.  **📁 Directory Scanner**: Discover hidden paths (admin panels, backups).
6.  **📡 Intruder Scan**: Detect devices on your local LAN/WiFi.
7.  **🌍 Subdomain Scanner**: Find subdomains via OSINT sources (crt.sh).
8.  **📖 DNS Scanner**: Deep audit of DNS records (A, MX, TXT, etc.).
9.  **🏗️ CMS Detector**: Identify technologies (WordPress, Joomla, etc.).
10. **📶 WiFi Analyzer**: Audit nearby WiFi networks for weak security configurations.

---

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/OmniScan.git
    cd OmniScan
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

    *Dependencies: `requests`, `rich`, `dnspython`*

3.  **(Optional) Wireless Tools**:
    For the WiFi Analyzer, ensure you have `nmcli` (Network Manager) installed (standard on most Linux distros).

---

## 🖥️ Usage

### Interactive Dashboard (Recommended)
Simply run the tool without arguments to enter the pro dashboard:
```bash
python3 main.py
```
*Navigate using numbers. The tool loops continuously, allowing multiple scans.*

### CLI Mode (Automation)
You can also use OmniScan in scripts or one-off commands:

```bash
# Scan Ports on a target
python3 main.py network 192.168.1.5 --ports 21 22 80 443

# Find Subdomains
python3 main.py subdomain google.com

# Check SSL Certificate
python3 main.py ssl google.com

# Scan Local Network (Intruder Scan)
python3 main.py local 192.168.1
```

### JSON Reporting
Save any scan result to a JSON file by using the `--report` flag (CLI) or answering "Y" in the dashboard.

```bash
python3 main.py --report network 127.0.0.1
# Output saved to scan_report.json
```

---

## ⚠️ Disclaimer

This tool is for **educational and defensive purposes only**. Do not use this tool on networks or systems you do not own or have explicit permission to test. The authors are not responsible for misuse.

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.
