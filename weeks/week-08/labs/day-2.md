# Week 08 · Day 2 (Tuesday) — LEFT JOIN and anti-join

**Goal:** Find missing matches and compute rates.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Customers without orders:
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

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db "SELECT c.customer_id FROM customers c LEFT JOIN orders o ON o.customer_id=c.customer_id WHERE o.order_id IS NULL;"
```

**Expected result:** `590`, `665`, `700`. Same Day has the highest return rate: 9.05%.

**Done when:** You found the 3 customers and the return rates per ship mode.

[← Back to week 08](../README.md)
