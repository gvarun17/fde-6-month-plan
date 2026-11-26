# Week 05 · Day 2 (Tuesday) — Pydantic models and status codes · API-key security

**Goal:** Part A: Validate input and document output. Part B: Protect all data endpoints with one dependency.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Pydantic models and status codes]** Add `OrderOut` and use `response_model=OrderOut` on the order endpoint.

2. Add `TicketIn` with `order_id: int = Field(gt=0)`, `subject: str = Field(min_length=3, max_length=120)` and `priority: str = Field(pattern="^P[123]$")`.

3. Add `POST /tickets` with `status_code=201` that stores tickets in a list for now.

4. Send a valid ticket and an invalid one (priority `P9`). Read the 422 error body.

5. **[Part B — API-key security]** Read the key from the environment: `API_KEY = os.environ.get("API_KEY", "dev-key-change-me")`.

6. Write `require_key(x_api_key: str | None = Header(default=None))` that raises `HTTPException(401)` when the key is wrong.

7. Add `dependencies=[Depends(require_key)]` to the order, customer and ticket endpoints. Keep `/health` public.

8. Restart with a key: `API_KEY=s3cret fastapi dev app/main.py`. Call with and without the header.

9. In `/docs`, see the header field. Write in your notes why API keys must use HTTPS in real deployments.

## Check that it works

```bash
# Part A
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8000/tickets -H 'Content-Type: application/json' -d '{"order_id":42,"subject":"Late box","priority":"P2"}'
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8000/tickets -H 'Content-Type: application/json' -d '{"order_id":42,"subject":"Hi","priority":"P9"}'
# Part B
curl -s -o /dev/null -w "%{http_code}\n" localhost:8000/orders/42
curl -s -o /dev/null -w "%{http_code}\n" -H 'X-API-Key: s3cret' localhost:8000/orders/42
```

**Expected result:** Part A: `201` then `422`. Part B: `401` then `200`.

**Done when:** Part A: Valid tickets return 201, invalid tickets return 422 with a clear message. Part B: All data endpoints need the key and `/health` does not.

[← Back to week 05](../README.md)
