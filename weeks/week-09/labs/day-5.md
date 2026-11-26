# Week 09 · Day 5 (Friday) — Test the API

**Goal:** Cover the happy and error paths with pytest and TestClient.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `tests/test_api.py` with tests for: health, 401 without key, order 42 (customer 496, total 85.2), 404, 422 for a bad ticket, and 13 orders for customer 572.

2. Run `DB_PATH=~/fde/repo/data/shop.db pytest -q`.

3. Add the project to Git with a README (how to run, endpoints, example curl).

4. Push to GitHub as `orders-api`.

## Check that it works

```bash
pytest -q
```

**Expected result:** `6 passed`.

**Done when:** Six tests pass and the repo is on GitHub.

[← Back to week 09](../README.md)
