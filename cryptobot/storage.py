"""Save price history to a CSV file."""
import csv
import os
from datetime import datetime


def save_price(coin, currency, price, path="prices.csv"):
    """Append one price reading to the CSV history file."""
    is_new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(["timestamp", "coin", "currency", "price"])
        writer.writerow(
            [datetime.now().isoformat(timespec="seconds"), coin, currency, price]
        )