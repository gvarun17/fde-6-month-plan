# Week 05 · Day 3 (Wednesday) — Unit tests with pytest

**Goal:** Test the metrics functions with small, fake data.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `tests/test_metrics.py`:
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

## Check that it works

```bash
pytest -q
```

**Expected result:** `4 passed` (or more).

**Done when:** All tests pass and none of them reads the real data folder.

[← Back to week 05](../README.md)
