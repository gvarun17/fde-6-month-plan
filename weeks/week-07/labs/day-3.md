# Week 07 · Day 3 (Wednesday) — HAVING and CASE

**Goal:** Filter groups and create categories in SQL.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Price bands:
   ```sql
   SELECT CASE WHEN unit_price > 500 THEN 'Premium'
               WHEN unit_price > 100 THEN 'Mid' ELSE 'Budget' END AS band,
          COUNT(*) AS products
   FROM products GROUP BY band;
   ```

2. Revenue per sub-category above 1 million (join comes next week, but this one is given):
   ```sql
   SELECT p.sub_category, ROUND(SUM(p.unit_price * oi.quantity * (1 - oi.discount)), 2) AS revenue
   FROM order_items oi JOIN products p ON p.product_id = oi.product_id
   GROUP BY p.sub_category
   HAVING revenue > 1000000
   ORDER BY revenue DESC;
   ```

3. Customers with 10 or more orders: `SELECT customer_id, COUNT(*) n FROM orders GROUP BY customer_id HAVING n >= 10 ORDER BY n DESC;`

4. Write a CASE that labels orders `fast` (First Class, Same Day) or `normal`, and count each label.

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db "SELECT CASE WHEN unit_price>500 THEN 'Premium' WHEN unit_price>100 THEN 'Mid' ELSE 'Budget' END b, COUNT(*) FROM products GROUP BY b;"
```

**Expected result:** `Budget|24`, `Mid|23`, `Premium|13`. The sub-category query returns 4 rows: Phones, Tables, Monitors, Bookcases.

**Done when:** Both results match and the fast/normal count is 971 fast and 4029 normal.

[← Back to week 07](../README.md)
