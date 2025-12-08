from datetime import datetime

def generate_html(report, target):
    now = datetime.utcnow().isoformat()
    parts = []
    parts.append(f"<h1>Scan Report for {target}</h1>")
    parts.append(f"<p>Generated (UTC): {now}</p>")
    parts.append('<h2>Summary</h2>')
    parts.append(f"<ul><li>SQL injection issues found: {len(report.get('sql_injection', []))}</li>"
                 f"<li>XSS issues found: {len(report.get('xss', []))}</li>"
                 f"<li>Missing security headers: {len(report.get('security_headers', {}).get('missing', []))}</li>"
                 f"<li>Directory listing: {report.get('directory_listing')}</li>"
                 f"<li>Open ports: {report.get('open_ports')}</li></ul>")

    parts.append('<h2>Details</h2>')
    parts.append('<h3>SQL Injection</h3>')
    if report.get('sql_injection'):
        for i in report['sql_injection']:
            parts.append(f"<div><b>Payload:</b> {i['payload']}<pre>{i.get('evidence_snippet','')}</pre></div>")
    else:
        parts.append("<p>No SQL injection evidence found.</p>")

    parts.append('<h3>XSS</h3>')
    if report.get('xss'):
        for i in report['xss']:
            parts.append(f"<div><b>Payload:</b> {i['payload']}<pre>{i.get('evidence_snippet','')[:400]}</pre></div>")
    else:
        parts.append("<p>No XSS evidence found.</p>")

    parts.append('<h3>Security Headers</h3>')
    sh = report.get('security_headers', {})
    parts.append(f"<p>Missing: {sh.get('missing')}</p>")
    parts.append(f"<p>Present: {sh.get('present')}</p>")

    parts.append('<h3>Directory Listing</h3>')
    parts.append(f"<p>{report.get('directory_listing')}</p>")

    parts.append('<h3>Open Ports</h3>')
    parts.append(f"<p>{report.get('open_ports')}</p>")

    html = '<html><head><meta charset="utf-8"><title>Scan Report</title><link rel="stylesheet" href="style.css"></head><body>' + '\n'.join(parts) + '</body></html>'
    return html
