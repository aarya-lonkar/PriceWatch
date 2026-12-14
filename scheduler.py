
import schedule
import time

from scraper import get_books
from database import save_books

def track_prices():
    print("Checking book prices...")

    books = get_books()
    save_books(books)

    print("Price tracking completed!")

# Run once immediately
track_prices()

# Repeat every day
schedule.every(1).day.do(track_prices)

print("PriceWatch is running...")

while True:
    schedule.run_pending()
    time.sleep(60)
