# Week 03 · Day 5 (Friday) — Capstone 1 (parts 1 and 2)

**Goal:** Part A: Build the metrics and the report for Capstone 1 (see `capstones/capstone-1/README.md`). Part B: Finish Capstone 1 to portfolio quality.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Capstone 1, part 1 — account health metrics]** Read `capstones/capstone-1/README.md` in the course repo.

2. In `metrics.py` add `account_health(orders, items, products, customer_id)`. It returns a dict: order count, revenue (excluding Cancelled), last order date, return count, cancelled count.

3. Add `health_score()` with simple, documented rules (for example: start at 100, −20 if no order in the last 180 days of the data, −10 per return above 1, −10 per cancellation).

4. Add `brightline/fx.py` with `usd_to(currency)` that uses `get_json` and caches the rate in memory.

5. Add an `--account ID` option to `cli.py` that prints the metrics, the score and the revenue in USD and EUR. Run it for customer 572.

6. **[Part B — Capstone 1, part 2 — tests, report and publish]** Mock the FX API in a test with `monkeypatch`:
   ```python
   def test_usd_to_eur(monkeypatch):
       import brightline.fx as fx
       monkeypatch.setattr(fx, "get_json", lambda *a, **k: {"rates": {"EUR": 0.5}})
       fx._cache.clear()
       assert fx.usd_to("EUR") == 0.5
   ```

7. Add `--report out.md` to write a Markdown report: a table of the top 10 accounts by revenue with score, and a short "Risks" section.

8. Write the project README: problem, how to install, how to run, example output, design choices, limitations.

9. Run `ruff check .` and `pytest -q`. Tag the release: `git tag v1.0 && git push --tags`.

10. Add the project to the Projects table in your `fde-portfolio` README.

## Check that it works

```bash
# Part A
python -c "from brightline.cli import main; main(['--account', '572'])"
# Part B
pytest -q && python -m brightline.cli --report reports/account-health.md && head -20 reports/account-health.md
```

**Expected result:** Part A: A summary for customer 572 with 13 orders (your score depends on your documented rules). Part B: All tests pass, and the report starts with a title and a Markdown table of 10 accounts.

**Done when:** Part A: `--account 572` prints the metrics, the score and revenue in USD and one other currency. Part B: Capstone 1 is on GitHub with a README, tests that run offline, and a sample report.

[← Back to week 03](../README.md)
