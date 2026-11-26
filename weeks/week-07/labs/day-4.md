# Week 07 · Day 4 (Thursday) — Dates and text

**Goal:** Use SQLite date and text functions for time-based questions.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Orders per month in late 2025:
   ```sql
   SELECT strftime('%Y-%m', order_date) AS month, COUNT(*) FROM orders
   WHERE order_date >= '2025-09-01' GROUP BY month;
   ```

2. Average days to ship per mode:
   ```sql
   SELECT ship_mode, ROUND(AVG(julianday(ship_date) - julianday(order_date)), 2) AS avg_days
   FROM orders GROUP BY ship_mode ORDER BY avg_days;
   ```

3. Compare with `data/kb/shipping-policy.md`. Is each mode inside its promise?

4. Text: `SELECT UPPER(last_name) || ', ' || first_name AS name FROM customers LIMIT 3;`

5. Day of week: `strftime('%w', order_date)` (0 = Sunday). Count orders by weekday.

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db "SELECT ship_mode, ROUND(AVG(julianday(ship_date)-julianday(order_date)),2) FROM orders GROUP BY 1 ORDER BY 2;"
```

**Expected result:** `Same Day|0.0`, `First Class|1.52`, `Second Class|2.98`, `Standard|5.53`.

**Done when:** You can show orders per month (Nov 2025 = 313, Dec 2025 = 334) and days to ship per mode.

[← Back to week 07](../README.md)
