#Name :- Mayuri Dnyaneshwar Pawar
#Branch :- CO (23110220325)
#Real python Fake Jobs

import csv
import time
from typing import List, Dict
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://realpython.github.io/fake-jobs/"
OUTFILE = "fake_jobs_page1-3.csv"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; FakeJobsScraper/1.0; +https://example.org/bot)"
}

def fetch_page(url: str, retries: int = 3, backoff: float = 1.0) -> str:
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, headers=HEADERS, timeout=10)
            r.raise_for_status()
            return r.text
        except Exception as e:
            print(f"[fetch attempt {attempt}] {e}")
            if attempt < retries:
                time.sleep(backoff * attempt)
            else:
                raise

def parse_jobs_from_html(html: str) -> List[Dict[str, str]]:
    soup = BeautifulSoup(html, "html.parser")
    jobs: List[Dict[str, str]] = []

    
    
    cards = soup.find_all("div", class_="card-content")
    if not cards:
       
        cards = soup.find_all("article")
    if not cards:
        cards = soup.find_all("div", class_="card")

    for card in cards:
        title = ""
        company = ""
        location = ""

       
       
        h2 = card.find("h2")
        if h2:
            title = h2.get_text(strip=True)

        
        h3 = card.find("h3")
        if h3:
            company = h3.get_text(strip=True)

        
        loc_p = card.find("p", class_="location")
        if loc_p:
            location = loc_p.get_text(strip=True)
        else:
            
            
            for p in card.find_all("p"):
                txt = p.get_text(strip=True)
                if txt and ("," in txt or "Remote" in txt or txt.lower().endswith(", usa") or txt.lower().endswith("us")):
                    location = txt
                    break

        
        if not company and title and " at " in title:
            parts = title.split(" at ")
            if len(parts) >= 2:
                title = parts[0].strip()
                company = parts[1].strip()

        
        if title:
            jobs.append({
                "title": title,
                "company": company or "",
                "location": location or ""
            })

    return jobs

def main():
    all_jobs: List[Dict[str, str]] = []
    for page in range(1, 4): 
        url = BASE_URL if page == 1 else f"{BASE_URL}?page={page}"
        print(f"Fetching page {page}: {url}")
        html = fetch_page(url)
        jobs = parse_jobs_from_html(html)
        print(f"  -> Found {len(jobs)} job cards on page {page}")
        
        
        
        all_jobs.extend(jobs)
        time.sleep(0.5)  

    if not all_jobs:
        print("No jobs found. Check HTML structure or connectivity.")
        return

   
    fieldnames = ["title", "company", "location"]
    with open(OUTFILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in all_jobs:
            writer.writerow(row)

    print(f"Saved {len(all_jobs)} rows to {OUTFILE}")

if __name__ == "__main__":
    main()