#!/usr/bin/env python3
"""Create the practice datasets for this course.

The data is synthetic (fake). It is the same every time, because the
random seed is fixed. Only the Python standard library is used.

Usage:
    python3 scripts/make_data.py

Output (in the data/ folder):
    customers.csv, products.csv, orders.csv, order_items.csv,
    returns.csv, ab_test.csv, messy_sales.csv, web_sessions.csv
"""
import csv
import datetime as dt
import random
from pathlib import Path

SEED = 42
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data"

FIRST = ["James", "Mary", "Robert", "Patricia", "John", "Jennifer", "Michael",
         "Linda", "David", "Elizabeth", "William", "Barbara", "Richard", "Susan",
         "Joseph", "Jessica", "Thomas", "Sarah", "Carlos", "Maria", "Wei", "Priya",
         "Ahmed", "Fatima", "Kenji", "Aiko", "Olu", "Ngozi", "Liam", "Emma"]
LAST = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
        "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson",
        "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee",
        "Patel", "Kim", "Nguyen", "Chen", "Singh", "Khan", "Okafor", "Sato"]
CITIES = [
    ("New York", "NY", "East"), ("Boston", "MA", "East"), ("Philadelphia", "PA", "East"),
    ("Atlanta", "GA", "South"), ("Miami", "FL", "South"), ("Dallas", "TX", "South"),
    ("Austin", "TX", "South"), ("Chicago", "IL", "Central"), ("Detroit", "MI", "Central"),
    ("Minneapolis", "MN", "Central"), ("Denver", "CO", "West"), ("Seattle", "WA", "West"),
    ("San Francisco", "CA", "West"), ("Los Angeles", "CA", "West"), ("Phoenix", "AZ", "West"),
]
SEGMENTS = ["Consumer", "Corporate", "Home Office"]
CATALOG = {
    "Furniture": {"Chairs": (90, 400), "Tables": (150, 900), "Bookcases": (80, 500)},
    "Office Supplies": {"Paper": (5, 40), "Binders": (3, 30), "Storage": (20, 200), "Art": (4, 60)},
    "Technology": {"Phones": (100, 1100), "Accessories": (15, 250), "Monitors": (120, 700)},
}
SHIP_MODES = ["Standard", "Second Class", "First Class", "Same Day"]
RETURN_REASONS = ["Damaged", "Wrong item", "Not needed", "Late delivery"]


def write(name, header, rows):
    OUT.mkdir(exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote data/{name}: {len(rows)} rows")


def main():
    rng = random.Random(SEED)
    start = dt.date(2024, 1, 1)
    end = dt.date(2025, 12, 31)
    span = (end - start).days

    # customers
    customers = []
    for cid in range(1, 1001):
        fn, ln = rng.choice(FIRST), rng.choice(LAST)
        city, state, region = rng.choice(CITIES)
        signup = start - dt.timedelta(days=rng.randint(0, 700))
        customers.append([cid, fn, ln, f"{fn}.{ln}{cid}@example.com".lower(), city, state,
                          region, rng.choices(SEGMENTS, [0.52, 0.30, 0.18])[0], signup.isoformat()])
    write("customers.csv", ["customer_id", "first_name", "last_name", "email", "city", "state",
                            "region", "segment", "signup_date"], customers)

    # products
    products = []
    pid = 1
    for cat, subs in CATALOG.items():
        for sub, (lo, hi) in subs.items():
            for i in range(1, 7):
                price = round(rng.uniform(lo, hi), 2)
                cost = round(price * rng.uniform(0.55, 0.80), 2)
                products.append([pid, f"{sub} Model {chr(64 + i)}{pid}", cat, sub, price, cost])
                pid += 1
    write("products.csv", ["product_id", "product_name", "category", "sub_category",
                           "unit_price", "unit_cost"], products)

    # orders + order_items
    orders, items, returns = [], [], []
    for oid in range(1, 5001):
        # more orders later in the period (growth) and in Nov/Dec (seasonality)
        while True:
            d = start + dt.timedelta(days=rng.randint(0, span))
            weight = 0.6 + 0.4 * ((d - start).days / span) + (0.35 if d.month in (11, 12) else 0)
            if rng.random() < weight / 1.35:
                break
        mode = rng.choices(SHIP_MODES, [0.6, 0.2, 0.15, 0.05])[0]
        ship = d + dt.timedelta(days={"Standard": rng.randint(4, 7), "Second Class": rng.randint(2, 4),
                                      "First Class": rng.randint(1, 2), "Same Day": 0}[mode])
        status = rng.choices(["Delivered", "Shipped", "Cancelled"], [0.9, 0.06, 0.04])[0]
        orders.append([oid, d.isoformat(), ship.isoformat(), rng.randint(1, 1000), mode, status])
        for line in range(1, rng.choices([1, 2, 3, 4], [0.35, 0.35, 0.2, 0.1])[0] + 1):
            p = rng.choice(products)
            disc = rng.choices([0, 0.1, 0.2, 0.3], [0.6, 0.2, 0.15, 0.05])[0]
            items.append([oid, line, p[0], rng.randint(1, 6), disc])
        if status == "Delivered" and rng.random() < 0.08:
            returns.append([oid, (ship + dt.timedelta(days=rng.randint(2, 20))).isoformat(),
                            rng.choice(RETURN_REASONS)])
    orders.sort(key=lambda r: (r[1], r[0]))
    write("orders.csv", ["order_id", "order_date", "ship_date", "customer_id", "ship_mode", "status"], orders)
    write("order_items.csv", ["order_id", "line_no", "product_id", "quantity", "discount"], items)
    write("returns.csv", ["order_id", "return_date", "reason"], returns)

    # A/B test: treatment converts slightly better
    ab = []
    for uid in range(1, 10001):
        grp = "treatment" if rng.random() < 0.5 else "control"
        p = 0.112 if grp == "treatment" else 0.100
        conv = 1 if rng.random() < p else 0
        rev = round(rng.lognormvariate(3.6, 0.6), 2) if conv else 0
        ab.append([uid, grp, rng.choice(["mobile", "desktop", "tablet"]), conv, rev])
    write("ab_test.csv", ["user_id", "group", "device", "converted", "revenue"], ab)

    # web sessions (for Python week)
    sessions = []
    for sid in range(1, 3001):
        d = dt.datetime.combine(start, dt.time()) + dt.timedelta(days=rng.randint(0, span), seconds=rng.randint(0, 86399))
        pages = max(1, int(rng.gauss(5, 3)))
        sessions.append([sid, d.isoformat(sep=" "), rng.choice(["google", "direct", "email", "social", "ads"]),
                         rng.choice(["mobile", "desktop", "tablet"]), pages,
                         round(pages * rng.uniform(20, 90), 1), 1 if rng.random() < 0.04 + pages * 0.006 else 0])
    write("web_sessions.csv", ["session_id", "started_at", "source", "device", "pages_viewed",
                               "duration_sec", "purchased"], sessions)

    # messy data for cleaning labs
    messy = []
    fmts = ["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"]
    for i in range(1, 581):
        c = rng.choice(customers)
        p = rng.choice(products)
        d = start + dt.timedelta(days=rng.randint(0, span))
        name = f"{c[1]} {c[2]}"
        name = rng.choice([name, name.upper(), name.lower(), "  " + name + " "])
        region = rng.choice([c[6], c[6].lower(), c[6].upper(), ""])
        qty = rng.choice([str(rng.randint(1, 6))] * 9 + ["", "two"])
        price = rng.choice([f"{p[4]}", f"${p[4]}", f"{p[4]} USD"])
        messy.append([f"S{i:04d}", d.strftime(rng.choice(fmts)), name, region, p[3], qty, price])
    messy += [r[:] for r in rng.sample(messy, 20)]  # 20 exact duplicates
    rng.shuffle(messy)
    write("messy_sales.csv", ["sale_id", "sale_date", "customer_name", "region", "sub_category",
                              "quantity", "unit_price"], messy)


if __name__ == "__main__":
    main()
