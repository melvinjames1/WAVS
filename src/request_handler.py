import requests
from urllib.parse import urljoin

DEFAULT_HEADERS = {
    "User-Agent": "WebVulnScanner/1.0"
}

def fetch(url, params=None, timeout=10):
    try:
        r = requests.get(url, params=params, headers=DEFAULT_HEADERS, timeout=timeout, verify=False)
        return r
    except Exception as e:
        return None
