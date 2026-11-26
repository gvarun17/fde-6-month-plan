# Week 05 · Day 1 (Monday) — Hello FastAPI · Endpoints over the database

**Goal:** Part A: Run your first API and explore the automatic docs. Part B: Serve orders from SQLite with path and query parameters.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Hello FastAPI]** Create the project:
   ```bash
   mkdir -p ~/fde/projects/orders-api/app ~/fde/projects/orders-api/tests
   cd ~/fde/projects/orders-api
   python3 -m venv .venv && source .venv/bin/activate
   pip install "fastapi[standard]" pytest
   touch app/__init__.py
   ```

2. Create `app/main.py`:
   ```python
   from fastapi import FastAPI

   app = FastAPI(title="Brightline Orders API", version="0.1.0")

   @app.get("/health")
   def health():
       return {"status": "ok"}
   ```

3. Run `fastapi dev app/main.py`. Open http://127.0.0.1:8000/docs in your browser and try `/health`.

4. In a second terminal: `curl -s localhost:8000/health`.

5. **[Part B — Endpoints over the database]** Add `get_db()` (a generator dependency that opens `sqlite3` with `row_factory = sqlite3.Row` and closes it).

6. Add `GET /orders/{order_id}` that returns the order and its total (use a LEFT JOIN to order_items and products). Return `404` with `HTTPException` when the row is missing.

7. Add `GET /customers/{customer_id}/orders` with optional `status`, and `limit` / `offset` (`Query(20, ge=1, le=100)`).

8. Use `?` parameters in all SQL. Compare your code with `solutions/week-09-orders-api/app/main.py`.

## Check that it works

```bash
# Part A
curl -s localhost:8000/health
# Part B
curl -s localhost:8000/orders/42
curl -s "localhost:8000/customers/572/orders?limit=100" | python3 -c "import sys,json; print(json.load(sys.stdin)['count'])"
```

**Expected result:** Part A: `{"status":"ok"}` Part B: Order 42: customer 496, Standard, Delivered, total 85.2. Then `13`.

**Done when:** Part A: The server runs, `/docs` shows the endpoint, and curl returns the JSON. Part B: Both endpoints work and `/orders/999999` returns 404.

[← Back to week 05](../README.md)
