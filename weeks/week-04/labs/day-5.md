# Week 04 · Day 5 (Friday) — Window functions · Indexes, query plans and transactions

**Goal:** Part A: Rank, compare with the previous row, and compute running totals. Part B: Make lookups fast and changes safe.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Window functions]** Top product per category:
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

5. **[Part B — Indexes, query plans and transactions]** Copy the database first: `cp data/shop.db /tmp/shop_test.db` and use the copy in this lab.

6. Query plan before an index:
   ```sql
   EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 572;
   ```
   You see `SCAN orders`.

7. Create an index and check again: `CREATE INDEX idx_orders_customer ON orders(customer_id);` → `SEARCH orders USING INDEX idx_orders_customer`.

8. Transaction test:
   ```sql
   BEGIN;
   UPDATE orders SET status = 'Cancelled';
   SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';  -- 5000!
   ROLLBACK;
   SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';  -- 200 again
   ```

9. Constraint test: `CREATE TABLE t (qty INTEGER CHECK (qty > 0)); INSERT INTO t VALUES (0);` fails.

## Check that it works

```bash
# Part A
sqlite3 ~/fde/repo/data/shop.db < window.sql   # your first query saved in a file
# Part B
sqlite3 /tmp/shop_test.db "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id=572; SELECT COUNT(*) FROM orders WHERE status='Cancelled';"
```

**Expected result:** Part A: Furniture: `Tables Model A7`, Office Supplies: `Storage Model A31`, Technology: `Phones Model F48` (582323.74). December 2025 shows a change of +21 vs November. The average gap between orders is about 108.6 days. Part B: A line with `USING INDEX idx_orders_customer` and then `200`.

## Clean-up

- Delete the test copy: `rm /tmp/shop_test.db`.

**Done when:** Part A: All three window queries run and match the expected values. Part B: You saw SCAN change to SEARCH, and ROLLBACK restored the data.

[← Back to week 04](../README.md)
