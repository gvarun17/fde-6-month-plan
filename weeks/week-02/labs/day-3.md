# Week 02 · Day 3 (Wednesday) — Read tracebacks and fix bugs · Count and group with dicts and sets

**Goal:** Part A: Practise the debugging loop: run, read the last line, fix, run again. Part B: Use a dict to count order statuses and a set to find unique customers.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Read tracebacks and fix bugs]** Create `buggy.py` exactly as below. It has 4 bugs:
   ```python
   prices = ["19.99", "5.00", "two", "12.50"]
   total = 0
   for p in prices
       total = total + float(p)
   print("Average: " + total / len(prices))
   print(totl)
   ```

2. Run it. Fix the `SyntaxError` first (a missing `:`).

3. Run again. Fix the `ValueError` by skipping bad values: wrap the conversion in `try:` / `except ValueError: continue`.

4. Fix the `TypeError` (you cannot add str and float). Use an f-string.

5. Fix the `NameError` (spelling). Count only the valid prices for the average.

6. **[Part B — Count and group with dicts and sets]** In `~/fde/projects/python-basics`, create `status_counts.py`:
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

7. Run it from inside `~/fde/projects/python-basics` (the path is relative).

8. Do the same count with `Counter(row["ship_mode"] for row in csv.DictReader(f))`. Print `.most_common(2)`.

9. Make a tuple `(order_id, order_date)` for the first 3 rows and put them in a list.

## Check that it works

```bash
# Part A
python3 buggy.py
# Part B
cd ~/fde/projects/python-basics && python3 status_counts.py
```

**Expected result:** Part A: `Average: 12.50` (19.99 + 5.00 + 12.50 = 37.49, divided by 3 valid prices = 12.50), and no traceback. Part B: A dict with Delivered 4489, Shipped 311, Cancelled 200 (any order), then `unique customers: 997`.

**Done when:** Part A: The script runs without errors and you can name the 4 error types you fixed. Part B: Both counts match and `most_common(2)` shows Standard 3058 and Second Class 971.

[← Back to week 02](../README.md)
