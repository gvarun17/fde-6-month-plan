# Week 03 · Day 2 (Tuesday) — Unit tests with pytest · A command-line tool with logging

**Goal:** Part A: Test the metrics functions with small, fake data. Part B: Give the package a friendly CLI with options and logs.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Unit tests with pytest]** Create `tests/test_metrics.py`:
   ```python
   import pytest
   from brightline.metrics import line_revenue, status_counts

   def test_line_revenue_with_discount():
       assert line_revenue(100, 2, 0.1) == pytest.approx(180.0)

   def test_line_revenue_default_discount():
       assert line_revenue(10, 3) == 30

   @pytest.fixture
   def orders():
       return [{"status": "Delivered"}, {"status": "Delivered"}, {"status": "Cancelled"}]

   def test_status_counts(orders):
       assert status_counts(orders) == {"Delivered": 2, "Cancelled": 1}
   ```

2. Run `pytest -q`. If `status_counts` uses attributes instead of dict keys, adjust the fixture.

3. Add a test that uses `tmp_path`: write a 3-line CSV, point `read_csv` at it (add an optional `folder` parameter), and check the row count.

4. Make one test fail on purpose (change 180.0 to 181.0). Read the pytest output. Change it back.

5. **[Part B — A command-line tool with logging]** Create `brightline/cli.py`:
   ```python
   import argparse, logging
   from brightline.data import load_orders

   log = logging.getLogger("brightline")

   def main(argv=None) -> int:
       p = argparse.ArgumentParser(description="Brightline order tools")
       p.add_argument("--status", help="filter by status")
       p.add_argument("--year", type=int)
       p.add_argument("-v", "--verbose", action="store_true")
       a = p.parse_args(argv)
       logging.basicConfig(level=logging.DEBUG if a.verbose else logging.WARNING,
                           format="%(asctime)s %(levelname)s %(message)s")
       orders = load_orders()
       log.info("loaded %d orders", len(orders))
       if a.status:
           orders = [o for o in orders if o.status == a.status]
       if a.year:
           orders = [o for o in orders if o.order_date.year == a.year]
       print(len(orders))
       return 0

   if __name__ == "__main__":
       raise SystemExit(main())
   ```

6. Run `python -m brightline.cli --help`.

7. Run `python -m brightline.cli --status Cancelled` and then with `-v` to see the log line.

8. Add a test: `from brightline.cli import main; assert main(["--status", "Cancelled"]) == 0` and use `capsys` to check the printed `200`.

## Check that it works

```bash
# Part A
pytest -q
# Part B
python -m brightline.cli --status Cancelled; python -m brightline.cli --year 2025
```

**Expected result:** Part A: `4 passed` (or more). Part B: `200` then `2847`.

**Done when:** Part A: All tests pass and none of them reads the real data folder. Part B: The CLI has `--help`, filters work, and `-v` shows INFO logs.

[← Back to week 03](../README.md)
