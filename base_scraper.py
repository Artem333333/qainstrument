import requests
from bs4 import BeautifulSoup
import time


class BaseScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
        }

    def fetch(self, url, params):
        time.sleep(1.5)  
        try:
            res = requests.get(url, params=params, headers=self.headers, timeout=10)
            return res.text if res.status_code == 200 else ""
        except:
            return ""

    def extract(self, html, selector):
        if not html:
            return ""
        soup = BeautifulSoup(html, "html.parser")
        target = soup.select_one(selector)
        return target.get_text(separator=" ", strip=True) if target else ""
