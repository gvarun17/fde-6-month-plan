# Week 09 · Day 3 (Wednesday) — Pydantic models and status codes

**Goal:** Validate input and document output.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Add `OrderOut` and use `response_model=OrderOut` on the order endpoint.

2. Add `TicketIn` with `order_id: int = Field(gt=0)`, `subject: str = Field(min_length=3, max_length=120)` and `priority: str = Field(pattern="^P[123]$")`.

3. Add `POST /tickets` with `status_code=201` that stores tickets in a list for now.

4. Send a valid ticket and an invalid one (priority `P9`). Read the 422 error body.

## Check that it works

```bash
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8000/tickets -H 'Content-Type: application/json' -d '{"order_id":42,"subject":"Late box","priority":"P2"}'
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8000/tickets -H 'Content-Type: application/json' -d '{"order_id":42,"subject":"Hi","priority":"P9"}'
```

**Expected result:** `201` then `422`.

**Done when:** Valid tickets return 201, invalid tickets return 422 with a clear message.

[← Back to week 09](../README.md)
