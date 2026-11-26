# Week 06 · Day 2 (Tuesday) — Data-quality checks · Idempotent incremental load

**Goal:** Part A: Write reusable checks and a JSON quality report. Part B: Load orders into PostgreSQL with upserts and a watermark.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Data-quality checks]** Create `quality.py` with functions that return `{"check": name, "passed": bool, "failed_rows": n}`:
   - `unique_key(df, "order_id")`
   - `allowed_values(df, "status", {"Delivered", "Shipped", "Cancelled"})`
   - `date_order(df, "order_date", "ship_date")`
   - `same_day_cities(orders_with_city)` (allowed: New York, Chicago, Dallas, Los Angeles, Seattle)

2. Run all checks on the orders data (merge customers for the city).

3. Write `quality_report.json` with the results and a timestamp.

4. Exit with code 1 when a **critical** check fails (key or status), but only warn on the business-rule check.

5. **[Part B — Idempotent incremental load]** Start the Postgres from week 5 (`docker compose up -d db`).

6. Create a table `orders_sync` with `order_id` as primary key and a table `sync_state(name text primary key, watermark date)`.

7. Write `load_orders.py`: read the watermark (default `1900-01-01`), select orders with `order_date > watermark` from the CSV, upsert them:
   ```sql
   INSERT INTO orders_sync (order_id, order_date, customer_id, ship_mode, status)
   VALUES (%s, %s, %s, %s, %s)
   ON CONFLICT (order_id) DO UPDATE SET status = EXCLUDED.status, ship_mode = EXCLUDED.ship_mode;
   ```
   Then save the new watermark = max order_date.

8. Run it twice. The second run loads 0 rows. Change one status in the CSV copy and run again with `--full`: the row is updated, not duplicated.

## Check that it works

```bash
# Part A
python3 quality.py; echo "exit=$?"; python3 -m json.tool quality_report.json | head -30
# Part B
docker compose exec db psql -U app -d shop -tAc "SELECT COUNT(*), COUNT(DISTINCT order_id) FROM orders_sync;"
```

**Expected result:** Part A: Key, status and date checks pass. `same_day_cities` fails with 171 rows. The exit code is 0 because that check is a warning. Part B: `5000|5000` after any number of runs.

**Done when:** Part A: The report lists all 4 checks with correct pass/fail values. Part B: Repeated runs never create duplicates, and the second incremental run loads 0 rows.

[← Back to week 06](../README.md)
