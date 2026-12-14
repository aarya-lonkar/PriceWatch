import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/catalogue/page-1.html"


def get_books(url=URL):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    books = []
    for item in soup.select("article.product_pod"):
        title = item.h3.a["title"]
        price_text = item.select_one("p.price_color").text
        price = float(price_text.replace("£", "").strip())
        books.append({"title": title, "price": price})
    return books


if __name__ == "__main__":
    for book in get_books():
        print(book)