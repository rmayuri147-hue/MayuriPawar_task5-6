#Name :- Mayuri Dnyaneshwar Pawar
#Branch :- CO (23110220325)
# books_scrape.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json
import time

BASE = "http://books.toscrape.com/"

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0 (compatible; Bot/1.0)"})

results = []
pages_to_scrape = 2
scraped_pages = 0
url = BASE  

while scraped_pages < pages_to_scrape and url:
    print(f"Fetching: {url}")
    try:
        resp = session.get(url, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        print("Request failed:", e)
        break

    soup = BeautifulSoup(resp.text, "lxml")
    for book in soup.select("article.product_pod"):
        title = book.h3.a.get("title", book.h3.a.text).strip()
        price = book.select_one("p.price_color").text.strip()
        results.append({"title": title, "price": price})

    scraped_pages += 1
    
    next_link = soup.select_one("li.next a")
    url = urljoin(url, next_link["href"]) if next_link else None
    time.sleep(1)

print(f"Scraped {len(results)} books from {scraped_pages} pages.")
print(results[:5])

with open("books_first_two_pages.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("Saved books_first_two_pages.json")