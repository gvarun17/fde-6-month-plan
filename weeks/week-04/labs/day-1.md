# Week 04 · Day 1 (Monday) — SELECT, WHERE, ORDER BY, LIMIT · Aggregates and GROUP BY

**Goal:** Part A: Read and filter rows from the Brightline database. Part B: Summarize orders and customers by group.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — SELECT, WHERE, ORDER BY, LIMIT]** Build the database if needed: `cd ~/fde/repo && python3 scripts/build_db.py`.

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

5. **[Part B — Aggregates and GROUP BY]** Customers per state, top 3:
   ```sql
   SELECT state, COUNT(*) AS customers FROM customers GROUP BY state ORDER BY customers DESC LIMIT 3;
   ```

6. Orders per year: `SELECT substr(order_date,1,4) AS year, COUNT(*) FROM orders GROUP BY year;`

7. Price statistics: `SELECT ROUND(AVG(unit_price),2), MIN(unit_price), MAX(unit_price) FROM products;`

8. Orders per status and ship mode: `GROUP BY status, ship_mode`.

9. Explain in your notes why `SELECT region, city, COUNT(*) FROM customers GROUP BY region` is a bad query.

## Check that it works

```bash
# Part A
sqlite3 ~/fde/repo/data/shop.db "SELECT COUNT(*) FROM customers WHERE state='TX'; SELECT product_name, unit_price FROM products ORDER BY unit_price LIMIT 1;"
# Part B
sqlite3 ~/fde/repo/data/shop.db "SELECT state, COUNT(*) c FROM customers GROUP BY state ORDER BY c DESC LIMIT 3;"
```

**Expected result:** Part A: `128` then `Binders Model A25|3.07`. Part B: `CA|151`, `TX|128`, `MA|81`.

**Done when:** Part A: Both results match and your queries are saved in `week07.sql`. Part B: You get the expected top 3 and 2153 orders in 2024 and 2847 in 2025.

[← Back to week 04](../README.md)
