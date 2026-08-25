import os
import re
import time
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"
PAGES_TO_SCRAPE = 3
DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")
OUTPUT_FILE = os.path.join(DATA_FOLDER, "books_dataset.csv")
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
}


def fetch_page(url):
    """Send an HTTP request and return the page content."""
    try:
        print(f"Fetching: {url}")
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        time.sleep(1)
        return response.text
    except requests.exceptions.RequestException as error:
        print(f"Request error for {url}: {error}")
        return None


def clean_title(book_tag):
    """Get a safe book title from the HTML snippet."""
    title_tag = book_tag.select_one("h3 a")
    if title_tag:
        return title_tag.get("title") or title_tag.get_text(strip=True)
    return "Unknown Title"


def clean_price(book_tag):
    """Extract and convert the price to a float value in GBP."""
    price_tag = book_tag.select_one("p.price_color")
    if not price_tag:
        return float("nan")

    price_text = price_tag.get_text(strip=True)
    cleaned_price = price_text.replace("Â", "").replace("£", "").replace(",", "").strip()

    if not cleaned_price:
        return float("nan")

    try:
        return round(float(cleaned_price), 2)
    except ValueError:
        match = re.search(r"\d+(?:\.\d+)?", cleaned_price)
        if match:
            return round(float(match.group(0)), 2)
        return float("nan")


def clean_rating(book_tag):
    """Convert star rating words like 'Three' into numbers 1 to 5."""
    rating_tag = book_tag.select_one("p.star-rating")
    if not rating_tag:
        return 0

    rating_classes = rating_tag.get("class", [])
    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5,
    }

    for class_name in rating_classes:
        if class_name in rating_map:
            return rating_map[class_name]

    return 0


def clean_availability(book_tag):
    """Get availability text safely."""
    availability_tag = book_tag.select_one("p.instock.availability")
    if not availability_tag:
        return "Not available"
    return " ".join(availability_tag.get_text(" ", strip=True).split())


def parse_books_from_page(html_content):
    """Extract all required details from one page of HTML."""
    soup = BeautifulSoup(html_content, "html.parser")
    book_cards = soup.select("article.product_pod")
    books = []

    for card in book_cards:
        book_url_tag = card.select_one("h3 a")
        book_url = ""
        if book_url_tag and book_url_tag.get("href"):
            book_url = urljoin(BASE_URL, book_url_tag["href"])

        book = {
            "title": clean_title(card),
            "price_gbp": clean_price(card),
            "rating": clean_rating(card),
            "availability": clean_availability(card),
            "url": book_url,
        }
        books.append(book)

    return books


def scrape_books(pages_to_scrape=PAGES_TO_SCRAPE):
    """Scrape a limited number of pages and return a DataFrame."""
    os.makedirs(DATA_FOLDER, exist_ok=True)

    all_books = []
    current_url = START_URL

    for page_number in range(1, pages_to_scrape + 1):
        html_text = fetch_page(current_url)
        if html_text is None:
            break

        books_on_page = parse_books_from_page(html_text)
        all_books.extend(books_on_page)
        print(f"Page {page_number}: {len(books_on_page)} books collected.")

        if page_number == pages_to_scrape:
            break

        soup = BeautifulSoup(html_text, "html.parser")
        next_link = soup.select_one("li.next a")
        if next_link and next_link.get("href"):
            current_url = urljoin(BASE_URL, next_link["href"])
        else:
            print("No next page found. Stopping early.")
            break

    df = pd.DataFrame(all_books, columns=["title", "price_gbp", "rating", "availability", "url"])
    df = df.drop_duplicates().reset_index(drop=True)
    df = df.replace({"title": {"Unknown Title": ""}})
    df = df.dropna(subset=["title"]).reset_index(drop=True)
    df["price_gbp"] = pd.to_numeric(df["price_gbp"], errors="coerce")
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(0).astype(int)
    df["availability"] = df["availability"].fillna("Not available")

    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nDataset saved to: {OUTPUT_FILE}")
    print(f"Total rows saved: {len(df)}")
    return df


if __name__ == "__main__":
    print("Starting Book Data Web Scraping project...")
    scrape_books()
    print("Scraping completed successfully.")
