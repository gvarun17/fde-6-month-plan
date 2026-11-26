# Week 09 · Day 4 (Thursday) — API-key security

**Goal:** Protect all data endpoints with one dependency.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Read the key from the environment: `API_KEY = os.environ.get("API_KEY", "dev-key-change-me")`.

2. Write `require_key(x_api_key: str | None = Header(default=None))` that raises `HTTPException(401)` when the key is wrong.

3. Add `dependencies=[Depends(require_key)]` to the order, customer and ticket endpoints. Keep `/health` public.

4. Restart with a key: `API_KEY=s3cret fastapi dev app/main.py`. Call with and without the header.

5. In `/docs`, see the header field. Write in your notes why API keys must use HTTPS in real deployments.

## Check that it works

```bash
curl -s -o /dev/null -w "%{http_code}\n" localhost:8000/orders/42
curl -s -o /dev/null -w "%{http_code}\n" -H 'X-API-Key: s3cret' localhost:8000/orders/42
```

**Expected result:** `401` then `200`.

**Done when:** All data endpoints need the key and `/health` does not.

[← Back to week 09](../README.md)
