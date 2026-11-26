# Week 03 · Day 4 (Thursday) — Loops over a customer file

**Goal:** Read `orders.csv` line by line and count values with a loop.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `count_cancelled.py`:
   ```python
   path = "/home/YOUR_USER/fde/repo/data/orders.csv"   # change YOUR_USER

   count = 0
   total = 0
   with open(path) as f:
       next(f)                      # skip the header line
       for line in f:
           parts = line.strip().split(",")
           total += 1
           if parts[5] == "Cancelled":
               count += 1

   print(f"Cancelled: {count} of {total} ({count / total:.1%})")
   ```

2. Run it. Then change the code to also count orders where `parts[1]` starts with `"2025"` (use `.startswith`).

3. Write a `while` loop that prints 5, 4, 3, 2, 1, `Go!`.

4. Use `for i in range(1, 6):` to print the first 5 order lines only. Use `break`.

## Check that it works

```bash
python3 count_cancelled.py
```

**Expected result:** `Cancelled: 200 of 5000 (4.0%)` and, after your change, 2847 orders in 2025.

**Done when:** Your script prints 200 cancelled orders and 2847 orders in 2025.

[← Back to week 03](../README.md)
