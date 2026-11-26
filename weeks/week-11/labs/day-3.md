# Week 11 · Day 3 (Wednesday) — Data-quality checks

**Goal:** Write reusable checks and a JSON quality report.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `quality.py` with functions that return `{"check": name, "passed": bool, "failed_rows": n}`:
   - `unique_key(df, "order_id")`
   - `allowed_values(df, "status", {"Delivered", "Shipped", "Cancelled"})`
   - `date_order(df, "order_date", "ship_date")`
   - `same_day_cities(orders_with_city)` (allowed: New York, Chicago, Dallas, Los Angeles, Seattle)

2. Run all checks on the orders data (merge customers for the city).

3. Write `quality_report.json` with the results and a timestamp.

4. Exit with code 1 when a **critical** check fails (key or status), but only warn on the business-rule check.

## Check that it works

```bash
python3 quality.py; echo "exit=$?"; python3 -m json.tool quality_report.json | head -30
```

**Expected result:** Key, status and date checks pass. `same_day_cities` fails with 171 rows. The exit code is 0 because that check is a warning.

**Done when:** The report lists all 4 checks with correct pass/fail values.

[← Back to week 11](../README.md)
