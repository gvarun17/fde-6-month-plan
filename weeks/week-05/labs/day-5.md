# Week 05 · Day 5 (Friday) — Docker Compose with PostgreSQL · API on PostgreSQL

**Goal:** Part A: Start the database and a loader job with one command. Part B: Make the API read from PostgreSQL through `DATABASE_URL`.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Docker Compose with PostgreSQL]** `pip install "psycopg[binary]"` and add it to `requirements.txt`.

2. Create `loader/load.py` that connects with `psycopg.connect(os.environ["DATABASE_URL"])`, creates the 5 tables (same schema as `scripts/build_db.py`) and loads each CSV with `cur.copy("COPY orders FROM STDIN WITH (FORMAT csv, HEADER true)")`.

3. Create `compose.yaml`:
   ```yaml
   services:
     db:
       image: postgres:16
       environment: {POSTGRES_USER: app, POSTGRES_PASSWORD: app, POSTGRES_DB: shop}
       volumes: [pgdata:/var/lib/postgresql/data]
       healthcheck:
         test: ["CMD-SHELL", "pg_isready -U app -d shop"]
         interval: 3s
         retries: 20
     loader:
       build: .
       command: python loader/load.py
       environment: {DATABASE_URL: "postgresql://app:app@db:5432/shop"}
       volumes: ["~/fde/repo/data:/data:ro"]
       depends_on: {db: {condition: service_healthy}}
   volumes:
     pgdata:
   ```

4. Add `COPY loader ./loader` to the Dockerfile. Run `docker compose up --build loader`.

5. **[Part B — API on PostgreSQL]** In `app/main.py`, if `DATABASE_URL` is set, `get_db()` opens a psycopg connection with `row_factory=dict_row`; otherwise use SQLite. Change `?` to `%s` in SQL for Postgres (or keep two query strings).

6. Add the `api` service to `compose.yaml`: build `.`, port `8000:8000`, `API_KEY` and `DATABASE_URL` env vars, `depends_on` the healthy db.

7. `docker compose up -d --build api`.

8. Update `/health` to run `SELECT 1` and return `{"status": "ok", "db": "ok"}`.

9. Run your tests against SQLite locally. Commit the Dockerfile, compose file and loader.

## Check that it works

```bash
# Part A
docker compose exec db psql -U app -d shop -tAc "SELECT COUNT(*) FROM orders;"
# Part B
curl -s localhost:8000/health && curl -s -H 'X-API-Key: s3cret' "localhost:8000/customers/572/orders?limit=100" | python3 -c "import sys,json;print(json.load(sys.stdin)['count'])"
```

**Expected result:** Part A: `5000` Part B: `{"status":"ok","db":"ok"}` then `13`.

## Clean-up

- Keep the stack for the next lab. Later: `docker compose down -v`.
- `docker compose down` stops everything. Add `-v` to also delete the database volume.

**Done when:** Part A: The loader job fills PostgreSQL with all 5 tables and the counts match the CSV files. Part B: The API in Compose reads from PostgreSQL and the results match the SQLite version.

[← Back to week 05](../README.md)
