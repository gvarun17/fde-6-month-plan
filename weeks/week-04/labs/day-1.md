# Week 04 · Day 1 (Monday) — Count and group with dicts and sets

**Goal:** Use a dict to count order statuses and a set to find unique customers.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `~/fde/projects/python-basics`, create `status_counts.py`:
   ```python
   import csv
   from collections import Counter

   PATH = "../../repo/data/orders.csv"

   status_counts = {}
   customers = set()
   with open(PATH, newline="") as f:
       for row in csv.DictReader(f):
           s = row["status"]
           status_counts[s] = status_counts.get(s, 0) + 1
           customers.add(row["customer_id"])

   print(status_counts)
   print("unique customers:", len(customers))
   ```

2. Run it from inside `~/fde/projects/python-basics` (the path is relative).

3. Do the same count with `Counter(row["ship_mode"] for row in csv.DictReader(f))`. Print `.most_common(2)`.

4. Make a tuple `(order_id, order_date)` for the first 3 rows and put them in a list.

## Check that it works

```bash
cd ~/fde/projects/python-basics && python3 status_counts.py
```

**Expected result:** A dict with Delivered 4489, Shipped 311, Cancelled 200 (any order), then `unique customers: 997`.

**Done when:** Both counts match and `most_common(2)` shows Standard 3058 and Second Class 971.

[← Back to week 04](../README.md)
