# Week 04 · Day 3 (Wednesday) — SQL from Python and SQL injection · INNER JOIN: revenue by category and region

**Goal:** Part A: Query the database from Python with parameters, and see why f-strings are dangerous. Part B: Join 3–4 tables to compute revenue.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — SQL from Python and SQL injection]** Create `~/fde/projects/sql/orders_lookup.py`:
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

5. **[Part B — INNER JOIN: revenue by category and region]** Open `cd ~/fde/repo && sqlite3 -header -column data/shop.db`.

6. Revenue by category:
   ```sql
   SELECT p.category, ROUND(SUM(p.unit_price * oi.quantity * (1 - oi.discount)), 2) AS revenue
   FROM order_items oi
   JOIN products p ON p.product_id = oi.product_id
   GROUP BY p.category ORDER BY revenue DESC;
   ```

7. Add `orders` and `customers` to get revenue by region. Join on `oi.order_id = o.order_id` and `o.customer_id = c.customer_id`.

8. Repeat both queries, but exclude Cancelled orders (`WHERE o.status <> 'Cancelled'`). Note the difference.

## Check that it works

```bash
# Part A
python3 ~/fde/projects/sql/orders_lookup.py 572 | cut -c1-3
# Part B
sqlite3 ~/fde/repo/data/shop.db "SELECT c.region, ROUND(SUM(p.unit_price*oi.quantity*(1-oi.discount)),2) r FROM order_items oi JOIN products p ON p.product_id=oi.product_id JOIN orders o ON o.order_id=oi.order_id JOIN customers c ON c.customer_id=o.customer_id GROUP BY 1 ORDER BY 2 DESC;"
```

**Expected result:** Part A: `13 ` (customer 572 has 13 orders). Part B: `West|3215827.3`, `South|2454071.02`, `Central|1936925.46`, `East|1933778.68`.

**Done when:** Part A: The safe version returns 13 rows for 572 and 0 rows for the injection string. Part B: Category revenue is Technology 4989672.1 first, and region revenue matches.

[← Back to week 04](../README.md)
