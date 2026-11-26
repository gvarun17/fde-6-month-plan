# Week 05 · Day 4 (Thursday) — A command-line tool with logging

**Goal:** Give the package a friendly CLI with options and logs.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `brightline/cli.py`:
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

2. Run `python -m brightline.cli --help`.

3. Run `python -m brightline.cli --status Cancelled` and then with `-v` to see the log line.

4. Add a test: `from brightline.cli import main; assert main(["--status", "Cancelled"]) == 0` and use `capsys` to check the printed `200`.

## Check that it works

```bash
python -m brightline.cli --status Cancelled; python -m brightline.cli --year 2025
```

**Expected result:** `200` then `2847`.

**Done when:** The CLI has `--help`, filters work, and `-v` shows INFO logs.

[← Back to week 05](../README.md)
