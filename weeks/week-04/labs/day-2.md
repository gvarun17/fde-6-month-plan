# Week 04 · Day 2 (Tuesday) — HAVING and CASE · Dates and text

**Goal:** Part A: Filter groups and create categories in SQL. Part B: Use SQLite date and text functions for time-based questions.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — HAVING and CASE]** Price bands:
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

5. **[Part B — Dates and text]** Orders per month in late 2025:
   ```sql
   SELECT strftime('%Y-%m', order_date) AS month, COUNT(*) FROM orders
   WHERE order_date >= '2025-09-01' GROUP BY month;
   ```

6. Average days to ship per mode:
   ```sql
   SELECT ship_mode, ROUND(AVG(julianday(ship_date) - julianday(order_date)), 2) AS avg_days
   FROM orders GROUP BY ship_mode ORDER BY avg_days;
   ```

7. Compare with `data/kb/shipping-policy.md`. Is each mode inside its promise?

8. Text: `SELECT UPPER(last_name) || ', ' || first_name AS name FROM customers LIMIT 3;`

9. Day of week: `strftime('%w', order_date)` (0 = Sunday). Count orders by weekday.

## Check that it works

```bash
# Part A
sqlite3 ~/fde/repo/data/shop.db "SELECT CASE WHEN unit_price>500 THEN 'Premium' WHEN unit_price>100 THEN 'Mid' ELSE 'Budget' END b, COUNT(*) FROM products GROUP BY b;"
# Part B
sqlite3 ~/fde/repo/data/shop.db "SELECT ship_mode, ROUND(AVG(julianday(ship_date)-julianday(order_date)),2) FROM orders GROUP BY 1 ORDER BY 2;"
```

**Expected result:** Part A: `Budget|24`, `Mid|23`, `Premium|13`. The sub-category query returns 4 rows: Phones, Tables, Monitors, Bookcases. Part B: `Same Day|0.0`, `First Class|1.52`, `Second Class|2.98`, `Standard|5.53`.

**Done when:** Part A: Both results match and the fast/normal count is 971 fast and 4029 normal. Part B: You can show orders per month (Nov 2025 = 313, Dec 2025 = 334) and days to ship per mode.

[← Back to week 04](../README.md)
