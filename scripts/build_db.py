#!/usr/bin/env python3
"""Load the CSV files in data/ into one SQLite database: data/shop.db.

Usage:
    python3 scripts/make_data.py   # first, if data/ is empty
    python3 scripts/build_db.py

Check:
    sqlite3 data/shop.db "SELECT COUNT(*) FROM orders;"   -> 5000
"""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DB = DATA / "shop.db"

SCHEMA = """
DROP TABLE IF EXISTS order_items; DROP TABLE IF EXISTS returns;
DROP TABLE IF EXISTS orders; DROP TABLE IF EXISTS products; DROP TABLE IF EXISTS customers;
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, first_name TEXT, last_name TEXT,
  email TEXT, city TEXT, state TEXT, region TEXT, segment TEXT, signup_date TEXT);
CREATE TABLE products (product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT,
  sub_category TEXT, unit_price REAL, unit_cost REAL);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, order_date TEXT, ship_date TEXT,
  customer_id INTEGER REFERENCES customers(customer_id), ship_mode TEXT, status TEXT);
CREATE TABLE order_items (order_id INTEGER REFERENCES orders(order_id), line_no INTEGER,
  product_id INTEGER REFERENCES products(product_id), quantity INTEGER, discount REAL,
  PRIMARY KEY (order_id, line_no));
CREATE TABLE returns (order_id INTEGER REFERENCES orders(order_id), return_date TEXT, reason TEXT);
"""


def load(con, table):
    with open(DATA / f"{table}.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    marks = ",".join("?" * len(header))
    con.executemany(f"INSERT INTO {table} ({','.join(header)}) VALUES ({marks})", body)
    print(f"loaded {table}: {len(body)} rows")


def main():
    if not (DATA / "orders.csv").exists():
        raise SystemExit("data/orders.csv not found. Run: python3 scripts/make_data.py")
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)
    for t in ["customers", "products", "orders", "order_items", "returns"]:
        load(con, t)
    con.commit()
    con.close()
    print(f"database ready: {DB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
