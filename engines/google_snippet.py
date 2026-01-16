from base_scraper import BaseScraper


def search(query: str, language_code: str = "ru") -> str:
    scraper = BaseScraper()
    url = "https://www.google.com/search"
    params = {"q": query, "hl": language_code}

    html = scraper.fetch_html(url, params)

    selectors = ".LGOv1b, .Z0LcW, .hgKElc"
    return scraper.parse_selector(html, selectors)
