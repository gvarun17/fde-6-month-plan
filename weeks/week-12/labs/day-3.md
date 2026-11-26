# Week 12 · Day 3 (Wednesday) — Integration tests

**Goal:** Test the API against a real PostgreSQL in a container.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `tests/fixtures/` with small CSVs (10 customers, 20 orders, 30 items) that you write by hand.

2. Create a test database service `db_test` in a `compose.test.yaml` (or use Testcontainers).

3. Write `tests/integration/test_api_db.py`: load the fixture with the pipeline function, then call endpoints with TestClient and check exact values from your fixture.

4. Add `make test-integration`. Keep `make test` for fast unit tests only.

## Check that it works

```bash
make test && make test-integration
```

**Expected result:** Unit tests and integration tests pass; the integration run removes its database at the end.

**Done when:** At least 5 integration tests pass against PostgreSQL.

[← Back to week 12](../README.md)
