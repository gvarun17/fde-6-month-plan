# Week 06 · Day 4 (Thursday) — Capstone 1, part 1 — account health metrics

**Goal:** Build the metrics and the report for Capstone 1 (see `capstones/capstone-1/README.md`).

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Read `capstones/capstone-1/README.md` in the course repo.

2. In `metrics.py` add `account_health(orders, items, products, customer_id)`. It returns a dict: order count, revenue (excluding Cancelled), last order date, return count, cancelled count.

3. Add `health_score()` with simple, documented rules (for example: start at 100, −20 if no order in the last 180 days of the data, −10 per return above 1, −10 per cancellation).

4. Add `brightline/fx.py` with `usd_to(currency)` that uses `get_json` and caches the rate in memory.

5. Add an `--account ID` option to `cli.py` that prints the metrics, the score and the revenue in USD and EUR. Run it for customer 572.

## Check that it works

```bash
python -c "from brightline.cli import main; main(['--account', '572'])"
```

**Expected result:** A summary for customer 572 with 13 orders (your score depends on your documented rules).

**Done when:** `--account 572` prints the metrics, the score and revenue in USD and one other currency.

[← Back to week 06](../README.md)
