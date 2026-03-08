import pandas as pd
import json
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def get_latest_file(prefix):
    files = sorted(RAW_DIR.glob(f"{prefix}_*.json"))
    return files[-1]


def load_json(file_path):
    with open(file_path) as f:
        data = json.load(f)
    return pd.DataFrame(data)


def main():

    customers_file = get_latest_file("customers")
    products_file = get_latest_file("products")
    orders_file = get_latest_file("orders")

    customers = load_json(customers_file)
    products = load_json(products_file)
    orders = load_json(orders_file)

    orders["total_price"] = orders["price"] * orders["quantity"]

    customers.to_csv(PROCESSED_DIR / "customers.csv", index=False)
    products.to_csv(PROCESSED_DIR / "products.csv", index=False)
    orders.to_csv(PROCESSED_DIR / "orders.csv", index=False)

    print("✅ Data transformation completed")


if __name__ == "__main__":
    main()