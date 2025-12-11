# OWASP ZAP Security Scanning Instructions

## Prerequisites

- OWASP ZAP installed (download from https://www.zaproxy.org/)
- Flask app running on http://localhost:5000

## Running the Automated Scan

### 1. Start OWASP ZAP from Command Line

**Windows:**

```cmd
cd "C:\Program Files\OWASP\Zed Attack Proxy"
zaproxy.bat -cmd -quickurl http://localhost:5000 -quickout zap-report.html
```

**Linux/Mac:**

```bash
zaproxy.sh -cmd -quickurl http://localhost:5000 -quickout zap-report.html
```

### 2. Alternative: Using Docker

**Run ZAP Baseline Scan (lightweight):**

```bash
docker run -t owasp/zap2docker-baseline:latest zap-baseline.py -t http://localhost:5000
```

**Run ZAP Full Scan (more thorough):**

```bash
docker run -t owasp/zap2docker-stable:latest zap-full-scan.py -t http://localhost:5000 -r zap-report.html
```

### 3. Manual GUI Scan

1. Open OWASP ZAP GUI
2. Click "Quick Start" tab
3. Enter URL: `http://localhost:5000`
4. Click "Attack"
5. Review results in the "Alerts" tab
6. Export report: Tools → Report → Generate HTML Report

### 4. Output Files

- `zap-report.html` - HTML report of vulnerabilities found
- `zap-report.md` - Markdown format report
- Console output shows scan progress and findings

### 5. Common ZAP Command Options

- `-quickurl` - URL to scan
- `-quickout` - Output file path
- `-cmd` - Run in command-line mode
- `-silent` - Silent mode (no output to console)
- `-config` - Custom config file
