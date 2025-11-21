from ..request_handler import fetch

xss_payloads = ['<script>alert(1)</script>', '<img src=x onerror=alert(1)>']

def test_xss(url):
    results = []
    for p in xss_payloads:
        r = fetch(url, params={'q': p})
        if r and r.text and p in r.text:
            results.append({'payload': p, 'evidence_snippet': r.text[r.text.find(p):r.text.find(p)+200]})
    return results
