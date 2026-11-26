# Week 08 · Day 5 (Friday) — Indexes, query plans and transactions

**Goal:** Make lookups fast and changes safe.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Copy the database first: `cp data/shop.db /tmp/shop_test.db` and use the copy in this lab.

2. Query plan before an index:
   ```sql
   EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 572;
   ```
   You see `SCAN orders`.

3. Create an index and check again: `CREATE INDEX idx_orders_customer ON orders(customer_id);` → `SEARCH orders USING INDEX idx_orders_customer`.

4. Transaction test:
   ```sql
   BEGIN;
   UPDATE orders SET status = 'Cancelled';
   SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';  -- 5000!
   ROLLBACK;
   SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';  -- 200 again
   ```

5. Constraint test: `CREATE TABLE t (qty INTEGER CHECK (qty > 0)); INSERT INTO t VALUES (0);` fails.

## Check that it works

```bash
sqlite3 /tmp/shop_test.db "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id=572; SELECT COUNT(*) FROM orders WHERE status='Cancelled';"
```

**Expected result:** A line with `USING INDEX idx_orders_customer` and then `200`.

## Clean-up

- Delete the test copy: `rm /tmp/shop_test.db`.

**Done when:** You saw SCAN change to SEARCH, and ROLLBACK restored the data.

[← Back to week 08](../README.md)
