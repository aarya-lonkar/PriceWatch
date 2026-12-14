
import sqlite3
from datetime import datetime

def save_books(books):
    conn = sqlite3.connect("prices.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            price REAL,
            date TEXT
        )
    """)

    for book in books:
        cursor.execute("""
            INSERT INTO prices (title, price, date)
            VALUES (?, ?, ?)
        """, (
            book["title"],
            book["price"],
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

    conn.commit()
    conn.close()

    print("Books saved successfully!")


if __name__ == "__main__":
    from scraper import get_books

    books = get_books()
    save_books(books)
