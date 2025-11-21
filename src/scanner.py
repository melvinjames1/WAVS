import urllib.parse
from .vulnerabilities import sql_injection, xss, security_headers, directory_listing, port_scanner
from .report.html_report import generate_html
from .report.pdf_report import generate_pdf
import socket

class Scanner:
    def __init__(self, target):
        self.target = target.rstrip('/')
        self.parsed = urllib.parse.urlparse(self.target)
        if not self.parsed.scheme:
            # assume http
            self.target = 'http://' + self.target
            self.parsed = urllib.parse.urlparse(self.target)

    def run_full_scan(self):
        report = {}
        report['sql_injection'] = sql_injection.test_sql_injection(self.target)
        report['xss'] = xss.test_xss(self.target)
        report['security_headers'] = security_headers.check_security_headers(self.target)
        report['directory_listing'] = directory_listing.check_directory_listing(self.target)
        host = self.parsed.hostname
        if host:
            report['open_ports'] = port_scanner.scan_ports(host)
        else:
            report['open_ports'] = []
        return report

    def generate_html_report(self, report, filename):
        html = generate_html(report, self.target)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)

    def generate_pdf_report(self, report, filename):
        generate_pdf(report, self.target, filename)
