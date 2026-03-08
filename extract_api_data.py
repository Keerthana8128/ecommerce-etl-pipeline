import json
import os
from datetime import datetime
from pathlib import Path

# Where we will save extracted data
RAW_DIR = Path("data/raw")

def ensure_dirs():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

def write_json(filename: str, data):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = RAW_DIR / f"{filename}_{ts}.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"✅ Saved: {out_path}")

def extract_mock_data():
    # Mock data (for now). Later we will replace this with real API calls.
    customers = [
        {"customer_id": 1, "name": "Asha", "email": "asha@example.com"},
        {"customer_id": 2, "name": "Ravi", "email": "ravi@example.com"},
    ]

    products = [
        {"product_id": 101, "name": "Keyboard", "price": 29.99},
        {"product_id": 102, "name": "Mouse", "price": 14.99},
    ]

    orders = [
        {
            "order_id": 1001,
            "customer_id": 1,
            "product_id": 101,
            "price": 29.99,
            "quantity": 1,
            "order_date": "2026-03-05",
        },
        {
            "order_id": 1002,
            "customer_id": 2,
            "product_id": 102,
            "price": 14.99,
            "quantity": 2,
            "order_date": "2026-03-05",
        },
    ]

    return customers, products, orders

def main():
    ensure_dirs()

    customers, products, orders = extract_mock_data()

    write_json("customers", customers)
    write_json("products", products)
    write_json("orders", orders)

    print("🎉 Extract step completed!")

if __name__ == "__main__":
    main()