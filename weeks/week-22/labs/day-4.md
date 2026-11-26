# Week 22 · Day 4 (Thursday) — Load test with Locust

**Goal:** Measure throughput and latency against an SLO.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. `pip install locust`. Create `locustfile.py` with a user that calls `GET /health` (weight 1) and `GET /orders/{random id}` (weight 5) on your local Orders API.

2. Run `locust -f locustfile.py --headless -u 50 -r 10 -t 1m --host http://localhost:8000 --csv load`.

3. Read `load_stats.csv`: requests/s, p50, p95, failures.

4. Define an SLO, for example "p95 < 200 ms at 50 users, 0% errors". Pass or fail?

5. Find one bottleneck (for example a missing index or a new DB connection per request) and fix it. Run again and compare.

## Check that it works

```bash
locust -f locustfile.py --headless -u 50 -r 10 -t 1m --host http://localhost:8000 --csv load && tail -1 load_stats.csv
```

**Expected result:** An `Aggregated` row with request count, failure count and percentile columns.

**Done when:** You have before/after numbers and an SLO verdict. (Only load-test your own services.)

[← Back to week 22](../README.md)
