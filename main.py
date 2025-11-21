import sys
from src.scanner import Scanner
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <target_url_or_domain>")
        return
    target = sys.argv[1].strip()
    os.makedirs('reports', exist_ok=True)
    scanner = Scanner(target)
    report = scanner.run_full_scan()
    html_path = os.path.join('reports', 'scan_report.html')
    pdf_path = os.path.join('reports', 'scan_report.pdf')
    scanner.generate_html_report(report, html_path)
    scanner.generate_pdf_report(report, pdf_path)
    print("Scan complete.")
    print(f"HTML report: {html_path}")
    print(f"PDF report: {pdf_path}")

if __name__ == '__main__':
    main()
