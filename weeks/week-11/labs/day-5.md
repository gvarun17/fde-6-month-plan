# Week 11 · Day 5 (Friday) — Signed webhook and a scheduled job

**Goal:** Receive order-status events safely and schedule the pipeline.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In your orders API, add:
   ```python
   import hmac, hashlib, os
   from fastapi import Request

   WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "whsec_dev").encode()

   @app.post("/webhooks/order-status", status_code=202)
   async def order_status(request: Request):
       body = await request.body()
       sig = request.headers.get("X-Signature", "")
       expected = hmac.new(WEBHOOK_SECRET, body, hashlib.sha256).hexdigest()
       if not hmac.compare_digest(sig, expected):
           raise HTTPException(status_code=401, detail="bad signature")
       event = await request.json()
       EVENTS.append(event)          # later: queue + upsert
       return {"accepted": True}
   ```

2. Send a signed event:
   ```bash
   BODY='{"order_id":42,"status":"Cancelled"}'
   SIG=$(printf '%s' "$BODY" | openssl dgst -sha256 -hmac whsec_dev | awk '{print $2}')
   curl -s -X POST localhost:8000/webhooks/order-status -H "X-Signature: $SIG" -d "$BODY"
   ```

3. Send the same body with a wrong signature. You get 401.

4. Schedule the loader every night: `crontab -e` and add `0 2 * * * cd ~/fde/projects/pipeline && .venv/bin/python load_orders.py >> load.log 2>&1`. Check with `crontab -l`.

## Check that it works

```bash
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8000/webhooks/order-status -H 'X-Signature: wrong' -d '{}'
```

**Expected result:** `401` for a bad signature, and `202` with `{"accepted":true}` for the correctly signed request.

## Clean-up

- Remove the cron line after the test if you do not want it: `crontab -e`.

**Done when:** Signed events are accepted, unsigned events are rejected, and the cron entry exists.

[← Back to week 11](../README.md)
