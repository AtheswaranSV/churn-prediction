# scrape_books.py
import requests
from bs4 import BeautifulSoup
import pandas as pd
import re 

def scrape_books(pages=3):
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    books = []
    for page in range(1, pages+1):
        url = base_url.format(page)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        for book in soup.find_all("article", class_="product_pod"):
         title = book.h3.a["title"]
         raw_price = book.find("p", class_="price_color").text
    # Clean up encoding issues like 'Â£51.77'
         clean_price = re.sub(r"[^0-9.]", "", raw_price)
         price = float(clean_price)
         rating = book.p["class"][1]
         books.append({"title": title, "price": price, "rating": rating})

    return pd.DataFrame(books)

if __name__ == "__main__":
    df = scrape_books(pages=5)
    df.to_csv("books.csv", index=False)
    print("Scraped", len(df), "books")
