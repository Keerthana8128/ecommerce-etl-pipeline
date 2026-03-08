import json
from pathlib import Path
from datetime import datetime

RAW_DIR = Path("data/raw")


def ensure_dirs():
    RAW_DIR.mkdir(parents=True, exist_ok=True)


def write_json(filename, data):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = RAW_DIR / f"{filename}_{timestamp}.json"

    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Saved: {file_path}")


def extract_data():
    customers = [
        {"customer_id": 1, "name": "John", "email": "john@email.com"},
        {"customer_id": 2, "name": "Sara", "email": "sara@email.com"},
    ]

    products = [
        {"product_id": 101, "name": "Keyboard", "price": 30},
        {"product_id": 102, "name": "Mouse", "price": 15},
    ]

    orders = [
        {
            "order_id": 1,
            "customer_id": 1,
            "product_id": 101,
            "price": 30,
            "quantity": 1,
            "order_date": "2026-03-05",
        },
        {
            "order_id": 2,
            "customer_id": 2,
            "product_id": 102,
            "price": 15,
            "quantity": 2,
            "order_date": "2026-03-05",
        },
    ]

    return customers, products, orders


def main():
    ensure_dirs()
    customers, products, orders = extract_data()
    write_json("customers", customers)
    write_json("products", products)
    write_json("orders", orders)
    print("Extract step completed!")


if __name__ == "__main__":
    main()