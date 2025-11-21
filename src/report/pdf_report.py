from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import textwrap

def generate_pdf(report, target, filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    x = 50
    y = height - 50
    line_height = 14
    c.setFont('Helvetica-Bold', 14)
    c.drawString(x, y, f"Scan Report for {target}")
    y -= 30
    c.setFont('Helvetica', 10)
    for k, v in [('SQL Injection', report.get('sql_injection', [])),
                 ('XSS', report.get('xss', [])),
                 ('Missing Security Headers', report.get('security_headers', {}).get('missing', [])),
                 ('Directory Listing', report.get('directory_listing')),
                 ('Open Ports', report.get('open_ports'))]:
        if y < 80:
            c.showPage()
            y = height - 50
        c.setFont('Helvetica-Bold', 11)
        c.drawString(x, y, str(k))
        y -= line_height
        c.setFont('Helvetica', 9)
        txt = str(v)
        for line in textwrap.wrap(txt, 90):
            c.drawString(x+10, y, line)
            y -= line_height
        y -= 10
    c.save()
