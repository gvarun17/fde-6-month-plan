# Week 09 · Day 2 (Tuesday) — Endpoints over the database

**Goal:** Serve orders from SQLite with path and query parameters.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Add `get_db()` (a generator dependency that opens `sqlite3` with `row_factory = sqlite3.Row` and closes it).

2. Add `GET /orders/{order_id}` that returns the order and its total (use a LEFT JOIN to order_items and products). Return `404` with `HTTPException` when the row is missing.

3. Add `GET /customers/{customer_id}/orders` with optional `status`, and `limit` / `offset` (`Query(20, ge=1, le=100)`).

4. Use `?` parameters in all SQL. Compare your code with `solutions/week-09-orders-api/app/main.py`.

## Check that it works

```bash
curl -s localhost:8000/orders/42
curl -s "localhost:8000/customers/572/orders?limit=100" | python3 -c "import sys,json; print(json.load(sys.stdin)['count'])"
```

**Expected result:** Order 42: customer 496, Standard, Delivered, total 85.2. Then `13`.

**Done when:** Both endpoints work and `/orders/999999` returns 404.

[← Back to week 09](../README.md)
