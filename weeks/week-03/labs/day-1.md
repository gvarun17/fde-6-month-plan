# Week 03 · Day 1 (Monday) — Create the brightline package · Model the data with dataclasses

**Goal:** Part A: Move your week 2 code into a package with modules. Part B: Load orders as typed objects instead of raw dicts.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Create the brightline package]** Create the project:
   ```bash
   mkdir -p ~/fde/projects/brightline-tools/{brightline,tests}
   cd ~/fde/projects/brightline-tools
   touch brightline/__init__.py
   python3 -m venv .venv && source .venv/bin/activate
   pip install pytest ruff
   git init
   ```

2. Create `brightline/data.py` with `DATA_DIR = Path.home() / "fde/repo/data"` and a function `read_csv(name) -> list[dict]` that uses `csv.DictReader`.

3. Create `brightline/metrics.py` with `line_revenue()` and `status_counts(orders)` (returns a dict).

4. Create `brightline/report.py` that prints the status counts. Run `python -m brightline.report`.

5. Commit: `git add . && git commit -m "Create brightline package"` (add `.venv/` to `.gitignore` first).

6. **[Part B — Model the data with dataclasses]** In `brightline/data.py` add:
   ```python
   from dataclasses import dataclass
   from datetime import date

   @dataclass(frozen=True)
   class Order:
       order_id: int
       order_date: date
       customer_id: int
       ship_mode: str
       status: str

       @property
       def is_open(self) -> bool:
           return self.status == "Shipped"

   def load_orders() -> list[Order]:
       return [Order(int(r["order_id"]), date.fromisoformat(r["order_date"]), int(r["customer_id"]),
                     r["ship_mode"], r["status"]) for r in read_csv("orders.csv")]
   ```

7. In the REPL: `from brightline.data import load_orders; o = load_orders(); o[0]`. See the nice `repr`.

8. Count open orders: `sum(x.is_open for x in o)`.

9. Try `o[0].status = "X"`. A frozen dataclass raises an error. Write in your notes why immutable data is safer.

## Check that it works

```bash
# Part A
cd ~/fde/projects/brightline-tools && python -m brightline.report
# Part B
python -c "from brightline.data import load_orders; o=load_orders(); print(len(o), sum(x.is_open for x in o), o[0].order_date.year)"
```

**Expected result:** Part A: The three status counts: Delivered 4489, Shipped 311, Cancelled 200. Part B: `5000 311 2024`

**Done when:** Part A: The package runs with `python -m` and the code is in Git. Part B: Orders load as dataclass objects with real `date` values.

[← Back to week 03](../README.md)
