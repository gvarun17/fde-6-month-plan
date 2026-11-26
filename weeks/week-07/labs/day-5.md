# Week 07 · Day 5 (Friday) — SQL from Python and SQL injection

**Goal:** Query the database from Python with parameters, and see why f-strings are dangerous.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `~/fde/projects/sql/orders_lookup.py`:
   ```python
   import sqlite3, sys
   from pathlib import Path

   DB = Path.home() / "fde/repo/data/shop.db"

   def orders_for_customer(con, customer_id):
       sql = "SELECT order_id, order_date, status FROM orders WHERE customer_id = ? ORDER BY order_date"
       return con.execute(sql, (customer_id,)).fetchall()

   if __name__ == "__main__":
       con = sqlite3.connect(DB)
       rows = orders_for_customer(con, sys.argv[1])
       print(len(rows), rows[:2])
   ```

2. Run `python3 orders_lookup.py 572`.

3. Now write an **unsafe** version that uses `f"... WHERE customer_id = {cid}"`. Run it with the argument `"0 OR 1=1"`. It returns all 5000 orders. This is SQL injection.

4. Run the safe version with `"0 OR 1=1"`. It returns 0 rows. Delete the unsafe file.

## Check that it works

```bash
python3 ~/fde/projects/sql/orders_lookup.py 572 | cut -c1-3
```

**Expected result:** `13 ` (customer 572 has 13 orders).

**Done when:** The safe version returns 13 rows for 572 and 0 rows for the injection string.

[← Back to week 07](../README.md)
