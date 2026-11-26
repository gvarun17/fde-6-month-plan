# Week 07 · Day 1 (Monday) — SELECT, WHERE, ORDER BY, LIMIT

**Goal:** Read and filter rows from the Brightline database.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Build the database if needed: `cd ~/fde/repo && python3 scripts/build_db.py`.

2. Open it: `cd ~/fde/repo && sqlite3 -header -column data/shop.db`. Type `.tables` and `.schema orders`.

3. Run:
   ```sql
   SELECT customer_id, first_name, city FROM customers WHERE state = 'TX' LIMIT 5;
   SELECT COUNT(*) FROM customers WHERE state = 'TX';
   SELECT product_name, unit_price FROM products ORDER BY unit_price ASC LIMIT 1;
   SELECT * FROM orders WHERE order_date BETWEEN '2025-12-24' AND '2025-12-26';
   SELECT product_name FROM products WHERE product_name LIKE 'Phones%';
   ```

4. Save your queries in `~/fde/projects/sql/week07.sql`. Run a file with `sqlite3 data/shop.db < file.sql`.

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db "SELECT COUNT(*) FROM customers WHERE state='TX'; SELECT product_name, unit_price FROM products ORDER BY unit_price LIMIT 1;"
```

**Expected result:** `128` then `Binders Model A25|3.07`.

**Done when:** Both results match and your queries are saved in `week07.sql`.

[← Back to week 07](../README.md)
