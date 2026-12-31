"""Collect Pakistani job postings through Jooble's official REST API."""
import csv
import json
import re
import time
from datetime import date, datetime
from getpass import getpass
from pathlib import Path

import requests

KEYWORDS = ['react developer', 'android developer', 'ios developer', 'wordpress developer', 'dot net developer', 'game developer', 'ai engineer', 'data engineer', 'it support', 'system administrator', 'software engineer', 'seo specialist', 'social media', 'business development', 'call center', 'customer service', 'finance manager', 'auditor', 'hr officer', 'admin officer', 'operations manager', 'supply chain', 'procurement', 'mechanical engineer', 'electrical engineer', 'architect', 'lecturer', 'nurse', 'pharmacist', 'receptionist']
PAGES_PER_KEYWORD = 3   # start small; raise after the first test works
DELAY_SECONDS = 2
FIELDS = ["id", "title", "company", "location", "snippet", "salary", "type",
          "source", "link", "updated", "keyword", "scraped_on"]


def clean(value):
    """Remove HTML tags, email addresses and phone numbers."""
    text = re.sub(r"<[^>]+>", " ", str(value or ""))
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[removed]", text)
    text = re.sub(r"(?<!\d)(\+92|0)[\s-]?3\d{2}[\s-]?\d{7}(?!\d)", "[removed]", text)
    return " ".join(text.split())


def fetch(key, keyword, page):
    body = {"keywords": keyword, "location": "Pakistan", "page": str(page)}
    response = requests.post(f"https://pk.jooble.org/api/{key}", json=body, timeout=30)
    if response.status_code != 200:
        # Do not print the URL: it contains your key.
        raise SystemExit(f"Jooble returned error {response.status_code}. Check your key or limit.")
    return response.json().get("jobs", [])


def main():
    key = getpass("Paste your Jooble API key (it stays hidden): ").strip()
    jobs = {}
    today = date.today().isoformat()
    try:
        for keyword in KEYWORDS:
            for page in range(1, PAGES_PER_KEYWORD + 1):
                found = fetch(key, keyword, page)
                for job in found:
                    row = {name: clean(job.get(name)) for name in FIELDS}
                    row["link"] = str(job.get("link", ""))
                    row["id"] = str(job.get("id", ""))
                    row["keyword"], row["scraped_on"] = keyword, today
                    jobs.setdefault(row["id"] or row["link"], row)
                print(f"{keyword}, page {page}: {len(found)} found, {len(jobs)} unique")
                time.sleep(DELAY_SECONDS)
                if not found:
                    break
    finally:
        if jobs:   # keep what was collected, even if a later request fails
            folder = Path("data/raw")
            folder.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            path = folder / f"jooble_{stamp}.csv"
            with path.open("w", newline="", encoding="utf-8-sig") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(jobs.values())
            dates = sorted(r["updated"][:10] for r in jobs.values() if r["updated"])
            print(f"Saved {len(jobs)} jobs to {path}")
            if dates:
                print(f"Posting dates: {dates[0]} to {dates[-1]}")


if __name__ == "__main__":
    main()
