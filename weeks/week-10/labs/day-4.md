# Week 10 · Day 4 (Thursday) — Docker Compose with PostgreSQL

**Goal:** Start the database and a loader job with one command.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. `pip install "psycopg[binary]"` and add it to `requirements.txt`.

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

## Check that it works

```bash
docker compose exec db psql -U app -d shop -tAc "SELECT COUNT(*) FROM orders;"
```

**Expected result:** `5000`

## Clean-up

- Keep the stack for the next lab. Later: `docker compose down -v`.

**Done when:** The loader job fills PostgreSQL with all 5 tables and the counts match the CSV files.

[← Back to week 10](../README.md)
