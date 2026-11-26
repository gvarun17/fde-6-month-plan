# Week 08 · Day 3 (Wednesday) — CTEs for readable analysis

**Goal:** Build a multi-step answer with CTEs.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Order totals, then top customers:
   ```sql
   WITH order_totals AS (
     SELECT o.order_id, o.customer_id, o.status,
            SUM(p.unit_price * oi.quantity * (1 - oi.discount)) AS total
     FROM orders o
     JOIN order_items oi ON oi.order_id = o.order_id
     JOIN products p ON p.product_id = oi.product_id
     GROUP BY o.order_id
   ),
   customer_revenue AS (
     SELECT customer_id, ROUND(SUM(total), 2) AS revenue, COUNT(*) AS orders
     FROM order_totals WHERE status <> 'Cancelled'
     GROUP BY customer_id
   )
   SELECT * FROM customer_revenue ORDER BY revenue DESC LIMIT 3;
   ```

2. Add a third CTE that joins `customers` to show the name and segment.

3. Write a CTE that counts orders above $5,000 (these need an Approver for Corporate accounts, see `b2b-onboarding.md`).

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db < top_customers.sql   # your CTE query saved in a file
```

**Expected result:** Customer 572 (38510.89), 308 (37871.18), 332 (33624.14). 409 orders are above $5,000.

**Done when:** Your CTE query gives the top 3 customers and the count of large orders.

[← Back to week 08](../README.md)
