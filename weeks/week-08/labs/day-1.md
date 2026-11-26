# Week 08 · Day 1 (Monday) — INNER JOIN: revenue by category and region

**Goal:** Join 3–4 tables to compute revenue.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Open `cd ~/fde/repo && sqlite3 -header -column data/shop.db`.

2. Revenue by category:
   ```sql
   SELECT p.category, ROUND(SUM(p.unit_price * oi.quantity * (1 - oi.discount)), 2) AS revenue
   FROM order_items oi
   JOIN products p ON p.product_id = oi.product_id
   GROUP BY p.category ORDER BY revenue DESC;
   ```

3. Add `orders` and `customers` to get revenue by region. Join on `oi.order_id = o.order_id` and `o.customer_id = c.customer_id`.

4. Repeat both queries, but exclude Cancelled orders (`WHERE o.status <> 'Cancelled'`). Note the difference.

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db "SELECT c.region, ROUND(SUM(p.unit_price*oi.quantity*(1-oi.discount)),2) r FROM order_items oi JOIN products p ON p.product_id=oi.product_id JOIN orders o ON o.order_id=oi.order_id JOIN customers c ON c.customer_id=o.customer_id GROUP BY 1 ORDER BY 2 DESC;"
```

**Expected result:** `West|3215827.3`, `South|2454071.02`, `Central|1936925.46`, `East|1933778.68`.

**Done when:** Category revenue is Technology 4989672.1 first, and region revenue matches.

[← Back to week 08](../README.md)
