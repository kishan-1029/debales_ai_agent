import requests
from bs4 import BeautifulSoup

URLS = [
    "https://debales.ai/",
    "https://debales.ai/blog"
]

def scrape_all():
    text_data = []

    for url in URLS:
        try:
            res = requests.get(url, timeout=10)
            soup = BeautifulSoup(res.text, "html.parser")
            text_data.append(soup.get_text(separator=" ", strip=True))
        except:
            continue

    return "\n".join(text_data)