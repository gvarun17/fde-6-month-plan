# Week 06 · Day 4 (Thursday) — One stack: pipeline, database, API · Integration tests

**Goal:** Part A: Run all parts with Compose and make the pipeline a one-off service. Part B: Test the API against a real PostgreSQL in a container.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — One stack: pipeline, database, API]** In `compose.yaml` define `db`, `pipeline` (runs `python -m pipeline run --full`, `restart: "no"`) and `api`.

2. Use `env_file: .env` for the api and pipeline services.

3. Add endpoints: `GET /quality/latest` (returns the last quality report) and `GET /customers/{id}/health`.

4. `make up` then `make load`. Call all endpoints.

5. **[Part B — Integration tests]** Create `tests/fixtures/` with small CSVs (10 customers, 20 orders, 30 items) that you write by hand.

6. Create a test database service `db_test` in a `compose.test.yaml` (or use Testcontainers).

7. Write `tests/integration/test_api_db.py`: load the fixture with the pipeline function, then call endpoints with TestClient and check exact values from your fixture.

8. Add `make test-integration`. Keep `make test` for fast unit tests only.

## Check that it works

```bash
# Part A
make up && make load && curl -s -H "X-API-Key: $(grep API_KEY .env | cut -d= -f2)" localhost:8000/quality/latest | head -c 300
# Part B
make test && make test-integration
```

**Expected result:** Part A: A JSON quality report with the same-day warning (171 rows). Part B: Unit tests and integration tests pass; the integration run removes its database at the end.

**Done when:** Part A: The stack starts with `make up`, loads with `make load`, and all endpoints answer. Part B: At least 5 integration tests pass against PostgreSQL.

[← Back to week 06](../README.md)
