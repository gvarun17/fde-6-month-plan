# Week 12 · Day 2 (Tuesday) — One stack: pipeline, database, API

**Goal:** Run all parts with Compose and make the pipeline a one-off service.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `compose.yaml` define `db`, `pipeline` (runs `python -m pipeline run --full`, `restart: "no"`) and `api`.

2. Use `env_file: .env` for the api and pipeline services.

3. Add endpoints: `GET /quality/latest` (returns the last quality report) and `GET /customers/{id}/health`.

4. `make up` then `make load`. Call all endpoints.

## Check that it works

```bash
make up && make load && curl -s -H "X-API-Key: $(grep API_KEY .env | cut -d= -f2)" localhost:8000/quality/latest | head -c 300
```

**Expected result:** A JSON quality report with the same-day warning (171 rows).

**Done when:** The stack starts with `make up`, loads with `make load`, and all endpoints answer.

[← Back to week 12](../README.md)
