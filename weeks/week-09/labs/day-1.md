# Week 09 · Day 1 (Monday) — Hello FastAPI

**Goal:** Run your first API and explore the automatic docs.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create the project:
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

## Check that it works

```bash
curl -s localhost:8000/health
```

**Expected result:** `{"status":"ok"}`

**Done when:** The server runs, `/docs` shows the endpoint, and curl returns the JSON.

[← Back to week 09](../README.md)
