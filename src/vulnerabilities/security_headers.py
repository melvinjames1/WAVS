from ..request_handler import fetch

REQUIRED_HEADERS = [
    'content-security-policy',
    'x-frame-options',
    'x-xss-protection',
    'strict-transport-security',
    'referrer-policy',
]

def check_security_headers(url):
    r = fetch(url)
    missing = []
    present = {}
    if not r:
        return {'error': 'no_response', 'missing': REQUIRED_HEADERS}
    headers = {k.lower(): v for k, v in r.headers.items()}
    for h in REQUIRED_HEADERS:
        if h not in headers:
            missing.append(h)
        else:
            present[h] = headers[h]
    return {'missing': missing, 'present': present}
