from bs4 import BeautifulSoup

def extract_links(html, base_url=None):
    soup = BeautifulSoup(html, 'html.parser')
    links = set()
    for a in soup.find_all('a', href=True):
        links.add(a['href'])
    return list(links)
