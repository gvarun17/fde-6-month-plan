# Week 07 · Day 2 (Tuesday) — Aggregates and GROUP BY

**Goal:** Summarize orders and customers by group.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Customers per state, top 3:
   ```sql
   SELECT state, COUNT(*) AS customers FROM customers GROUP BY state ORDER BY customers DESC LIMIT 3;
   ```

2. Orders per year: `SELECT substr(order_date,1,4) AS year, COUNT(*) FROM orders GROUP BY year;`

3. Price statistics: `SELECT ROUND(AVG(unit_price),2), MIN(unit_price), MAX(unit_price) FROM products;`

4. Orders per status and ship mode: `GROUP BY status, ship_mode`.

5. Explain in your notes why `SELECT region, city, COUNT(*) FROM customers GROUP BY region` is a bad query.

## Check that it works

```bash
sqlite3 ~/fde/repo/data/shop.db "SELECT state, COUNT(*) c FROM customers GROUP BY state ORDER BY c DESC LIMIT 3;"
```

**Expected result:** `CA|151`, `TX|128`, `MA|81`.

**Done when:** You get the expected top 3 and 2153 orders in 2024 and 2847 in 2025.

[← Back to week 07](../README.md)
