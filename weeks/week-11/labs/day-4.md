# Week 11 · Day 4 (Thursday) — Idempotent incremental load

**Goal:** Load orders into PostgreSQL with upserts and a watermark.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Start the Postgres from week 10 (`docker compose up -d db`).

2. Create a table `orders_sync` with `order_id` as primary key and a table `sync_state(name text primary key, watermark date)`.

3. Write `load_orders.py`: read the watermark (default `1900-01-01`), select orders with `order_date > watermark` from the CSV, upsert them:
   ```sql
   INSERT INTO orders_sync (order_id, order_date, customer_id, ship_mode, status)
   VALUES (%s, %s, %s, %s, %s)
   ON CONFLICT (order_id) DO UPDATE SET status = EXCLUDED.status, ship_mode = EXCLUDED.ship_mode;
   ```
   Then save the new watermark = max order_date.

4. Run it twice. The second run loads 0 rows. Change one status in the CSV copy and run again with `--full`: the row is updated, not duplicated.

## Check that it works

```bash
docker compose exec db psql -U app -d shop -tAc "SELECT COUNT(*), COUNT(DISTINCT order_id) FROM orders_sync;"
```

**Expected result:** `5000|5000` after any number of runs.

**Done when:** Repeated runs never create duplicates, and the second incremental run loads 0 rows.

[← Back to week 11](../README.md)
