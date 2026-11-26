# Week 05 · Day 4 (Thursday) — PostgreSQL in a container with a volume · Dockerfile for the Orders API

**Goal:** Part A: Run a database whose data survives container restarts. Part B: Build and run your API as an image.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — PostgreSQL in a container with a volume]** Start Postgres:
   ```bash
   docker volume create pgdata
   docker run -d --name pg -e POSTGRES_USER=app -e POSTGRES_PASSWORD=app -e POSTGRES_DB=shop \
     -p 5432:5432 -v pgdata:/var/lib/postgresql/data postgres:16
   ```

2. Connect: `docker exec -it pg psql -U app -d shop`. Run `\l`, `\dt`, `SELECT version();`.

3. Create a table and insert a row: `CREATE TABLE notes (id serial PRIMARY KEY, body text); INSERT INTO notes (body) VALUES ('hello');`

4. Remove the container (`docker rm -f pg`) and start it again with the same command. The row is still there because of the volume.

5. **[Part B — Dockerfile for the Orders API]** In `~/fde/projects/orders-api`, run `pip freeze > requirements.txt`.

6. Create `.dockerignore`:
   ```
   .venv
   .git
   __pycache__
   *.db
   ```

7. Create `Dockerfile`:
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

8. Build: `docker build -t orders-api:0.1 .`

9. Run with the database mounted read-only:
   ```bash
   docker run -d --name api -p 8000:8000 -e API_KEY=s3cret \
     -v ~/fde/repo/data:/data:ro orders-api:0.1
   ```

## Check that it works

```bash
# Part A
docker exec pg psql -U app -d shop -tAc "SELECT body FROM notes;"
# Part B
curl -s localhost:8000/health && curl -s -H 'X-API-Key: s3cret' localhost:8000/orders/42
```

**Expected result:** Part A: `hello` (after the container was removed and started again). Part B: `{"status":"ok"}` then order 42 with total 85.2.

## Clean-up

- `docker rm -f pg` and `docker volume rm pgdata` when you finish this lab.
- `docker rm -f api`.

**Done when:** Part A: Data survived a container restart. Part B: The API runs from the image and answers on port 8000.

[← Back to week 05](../README.md)
