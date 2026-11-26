# Week 10 · Day 3 (Wednesday) — Dockerfile for the Orders API

**Goal:** Build and run your API as an image.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `~/fde/projects/orders-api`, run `pip freeze > requirements.txt`.

2. Create `.dockerignore`:
   ```
   .venv
   .git
   __pycache__
   *.db
   ```

3. Create `Dockerfile`:
   ```dockerfile
   FROM python:3.12-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   COPY app ./app
   RUN useradd -m appuser
   USER appuser
   ENV DB_PATH=/data/shop.db
   EXPOSE 8000
   CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

4. Build: `docker build -t orders-api:0.1 .`

5. Run with the database mounted read-only:
   ```bash
   docker run -d --name api -p 8000:8000 -e API_KEY=s3cret \
     -v ~/fde/repo/data:/data:ro orders-api:0.1
   ```

## Check that it works

```bash
curl -s localhost:8000/health && curl -s -H 'X-API-Key: s3cret' localhost:8000/orders/42
```

**Expected result:** `{"status":"ok"}` then order 42 with total 85.2.

## Clean-up

- `docker rm -f api`.

**Done when:** The API runs from the image and answers on port 8000.

[← Back to week 10](../README.md)
