# Week 02 · Day 4 (Thursday) — Functions for revenue · Read CSV, write JSON

**Goal:** Part A: Write small, reusable functions and join two files with a dict lookup. Part B: Produce a JSON summary file that another system could read.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Functions for revenue]** Create `revenue.py`:
   ```python
   import csv

   DATA = "../../repo/data"

   def line_revenue(price: float, qty: int, discount: float = 0.0) -> float:
       """Return the revenue of one order line after discount."""
       return price * qty * (1 - discount)

   def load_prices(path: str) -> dict:
       """Return {product_id: unit_price}."""
       with open(path, newline="") as f:
           return {r["product_id"]: float(r["unit_price"]) for r in csv.DictReader(f)}

   def total_revenue(items_path: str, prices: dict) -> float:
       total = 0.0
       with open(items_path, newline="") as f:
           for r in csv.DictReader(f):
               total += line_revenue(prices[r["product_id"]], int(r["quantity"]), float(r["discount"]))
       return total

   if __name__ == "__main__":
       prices = load_prices(f"{DATA}/products.csv")
       print(f"{total_revenue(f'{DATA}/order_items.csv', prices):,.2f}")
   ```

2. Run it. Test the function in the REPL: `from revenue import line_revenue; line_revenue(100, 2, 0.1)`.

3. Explain in your notes what `if __name__ == "__main__":` does.

4. **[Part B — Read CSV, write JSON]** Create `summary.py`. Use `csv.DictReader` on `customers.csv`. Build `{region: count}` and `{segment: count}`.

5. Write the result:
   ```python
   import json
   summary = {"customers": total, "by_region": by_region, "by_segment": by_segment}
   with open("summary.json", "w") as f:
       json.dump(summary, f, indent=2, sort_keys=True)
   ```

6. Read it back with `json.load` and print `summary["by_region"]["West"]`.

7. Pretty-print the file from the terminal with `python3 -m json.tool summary.json`.

## Check that it works

```bash
# Part A
python3 revenue.py
# Part B
python3 -m json.tool summary.json
```

**Expected result:** Part A: `9,540,602.47` (revenue of all order lines, all statuses). `line_revenue(100, 2, 0.1)` returns `180.0`. Part B: `customers: 1000`, regions Central 202 / East 209 / South 253 / West 336, segments Consumer 521 / Corporate 311 / Home Office 168.

**Done when:** Part A: The total matches and the function works when you import it. Part B: `summary.json` is valid JSON and all numbers match.

[← Back to week 02](../README.md)
