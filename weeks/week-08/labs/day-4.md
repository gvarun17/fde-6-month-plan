# Week 08 · Day 4 (Thursday) — Window functions

**Goal:** Rank, compare with the previous row, and compute running totals.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Top product per category:
   ```sql
   WITH pr AS (
     SELECT p.category, p.product_name,
            SUM(p.unit_price * oi.quantity * (1 - oi.discount)) AS revenue
     FROM order_items oi JOIN products p ON p.product_id = oi.product_id
     GROUP BY p.category, p.product_name
   )
   SELECT category, product_name, ROUND(revenue, 2) AS revenue FROM (
     SELECT *, RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rk FROM pr
   ) WHERE rk = 1;
   ```

2. Month-over-month order growth with LAG:
   ```sql
   WITH m AS (SELECT strftime('%Y-%m', order_date) AS month, COUNT(*) AS n FROM orders GROUP BY month)
   SELECT month, n, n - LAG(n) OVER (ORDER BY month) AS change FROM m;
   ```

3. Running total of orders in 2025: `SUM(n) OVER (ORDER BY month)`.

4. Average days between a customer's orders: use `LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date, order_id)`.

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db < window.sql   # your first query saved in a file
```

**Expected result:** Furniture: `Tables Model A7`, Office Supplies: `Storage Model A31`, Technology: `Phones Model F48` (582323.74). December 2025 shows a change of +21 vs November. The average gap between orders is about 108.6 days.

**Done when:** All three window queries run and match the expected values.

[← Back to week 08](../README.md)
