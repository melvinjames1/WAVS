from ..request_handler import fetch

def check_directory_listing(url):
    r = fetch(url)
    if not r or not r.text:
        return False
    text = r.text.lower()
    # Common patterns for directory listing
    if 'index of /' in text or '<title>index of' in text:
        return True
    # simple heuristic: many <a href> to files and no HTML structure
    if text.count('<a href') > 5 and '<html' not in text[:200]:
        return True
    return False
