# Week 06 · Day 3 (Wednesday) — Signed webhook and a scheduled job · Settings, structure and Makefile

**Goal:** Part A: Receive order-status events safely and schedule the pipeline. Part B: Create the Capstone 2 repository skeleton with typed settings.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Signed webhook and a scheduled job]** In your orders API, add:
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

5. **[Part B — Settings, structure and Makefile]** Create a new repo `brightline-integration` with the layout from the study content. Copy in your API (week 5–10) and pipeline (week 6).

6. `pip install pydantic-settings`. Create `app/settings.py`:
   ```python
   from pydantic_settings import BaseSettings, SettingsConfigDict

   class Settings(BaseSettings):
       model_config = SettingsConfigDict(env_file=".env", extra="ignore")
       database_url: str
       api_key: str
       webhook_secret: str
       log_level: str = "INFO"

   settings = Settings()
   ```

7. Create `.env.example` with fake values and copy it to `.env`. Check that `.env` is in `.gitignore`.

8. Create a `Makefile` with `up`, `down`, `load`, `test`, `lint`, `logs` targets.

## Check that it works

```bash
# Part A
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8000/webhooks/order-status -H 'X-Signature: wrong' -d '{}'
# Part B
make lint && python -c "from app.settings import settings; print(settings.log_level)"
```

**Expected result:** Part A: `401` for a bad signature, and `202` with `{"accepted":true}` for the correctly signed request. Part B: Lint passes and `INFO` is printed. Removing `API_KEY` from `.env` makes the import fail with a clear validation error.

## Clean-up

- Remove the cron line after the test if you do not want it: `crontab -e`.

**Done when:** Part A: Signed events are accepted, unsigned events are rejected, and the cron entry exists. Part B: The skeleton exists, settings are validated, and `make` targets work.

[← Back to week 06](../README.md)
