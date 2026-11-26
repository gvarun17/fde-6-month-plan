# Week 04 · Day 4 (Thursday) — LEFT JOIN and anti-join · CTEs for readable analysis

**Goal:** Part A: Find missing matches and compute rates. Part B: Build a multi-step answer with CTEs.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — LEFT JOIN and anti-join]** Customers without orders:
   ```sql
   SELECT c.customer_id, c.first_name, c.last_name
   FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id
   WHERE o.order_id IS NULL;
   ```

2. Return rate per ship mode (delivered orders only):
   ```sql
   SELECT o.ship_mode, COUNT(r.order_id) AS returns, COUNT(*) AS delivered,
          ROUND(100.0 * COUNT(r.order_id) / COUNT(*), 2) AS return_pct
   FROM orders o LEFT JOIN returns r ON r.order_id = o.order_id
   WHERE o.status = 'Delivered'
   GROUP BY o.ship_mode ORDER BY return_pct DESC;
   ```

3. Why does `COUNT(r.order_id)` count only returns but `COUNT(*)` counts all rows? Write the answer in your notes.

4. Return reasons: `SELECT reason, COUNT(*) FROM returns GROUP BY reason ORDER BY 2 DESC;`

5. **[Part B — CTEs for readable analysis]** Order totals, then top customers:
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

6. Add a third CTE that joins `customers` to show the name and segment.

7. Write a CTE that counts orders above $5,000 (these need an Approver for Corporate accounts, see `b2b-onboarding.md`).

## Check that it works

```bash
# Part A
sqlite3 ~/fde/repo/data/shop.db "SELECT c.customer_id FROM customers c LEFT JOIN orders o ON o.customer_id=c.customer_id WHERE o.order_id IS NULL;"
# Part B
sqlite3 ~/fde/repo/data/shop.db < top_customers.sql   # your CTE query saved in a file
```

**Expected result:** Part A: `590`, `665`, `700`. Same Day has the highest return rate: 9.05%. Part B: Customer 572 (38510.89), 308 (37871.18), 332 (33624.14). 409 orders are above $5,000.

**Done when:** Part A: You found the 3 customers and the return rates per ship mode. Part B: Your CTE query gives the top 3 customers and the count of large orders.

[← Back to week 04](../README.md)
