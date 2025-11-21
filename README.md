# Web Vulnerability Scanner
A modular Python-based web application vulnerability scanner.

Features:
- SQL Injection basic checks
- XSS basic checks
- Security headers checks
- Directory listing detection
- Basic port scanner
- HTML and PDF report generation

## Setup
1. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # Linux / macOS
   venv\Scripts\activate   # Windows
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run:
   ```
   python main.py https://example.com
   ```

## Notes
- This tool is for educational and authorized penetration testing only.
- Always have explicit permission before scanning websites.
