# Week 10 · Day 5 (Friday) — API on PostgreSQL

**Goal:** Make the API read from PostgreSQL through `DATABASE_URL`.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `app/main.py`, if `DATABASE_URL` is set, `get_db()` opens a psycopg connection with `row_factory=dict_row`; otherwise use SQLite. Change `?` to `%s` in SQL for Postgres (or keep two query strings).

2. Add the `api` service to `compose.yaml`: build `.`, port `8000:8000`, `API_KEY` and `DATABASE_URL` env vars, `depends_on` the healthy db.

3. `docker compose up -d --build api`.

4. Update `/health` to run `SELECT 1` and return `{"status": "ok", "db": "ok"}`.

5. Run your tests against SQLite locally. Commit the Dockerfile, compose file and loader.

## Check that it works

```bash
curl -s localhost:8000/health && curl -s -H 'X-API-Key: s3cret' "localhost:8000/customers/572/orders?limit=100" | python3 -c "import sys,json;print(json.load(sys.stdin)['count'])"
```

**Expected result:** `{"status":"ok","db":"ok"}` then `13`.

## Clean-up

- `docker compose down` stops everything. Add `-v` to also delete the database volume.

**Done when:** The API in Compose reads from PostgreSQL and the results match the SQLite version.

[← Back to week 10](../README.md)
