# Week 03 · Day 2 (Tuesday) — Types, conversion and f-strings

**Goal:** Calculate a price with discount and tax from command-line arguments.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `price_calc.py`:
   ```python
   import sys

   price = float(sys.argv[1])
   qty = int(sys.argv[2])
   discount = float(sys.argv[3])   # 0.1 means 10%
   TAX = 0.08

   subtotal = price * qty * (1 - discount)
   total = subtotal * (1 + TAX)
   print(f"Subtotal: {subtotal:.2f}")
   print(f"Total: {total:.2f}")
   ```

2. Run `python3 price_calc.py 100 1 0.1`.

3. In the REPL, test conversions: `int("7")`, `float("7.5")`, `str(42)`, `int("two")`. Read the error of the last one.

4. Change TAX to `0.1` and run again. Change it back.

## Check that it works

```bash
python3 price_calc.py 100 1 0.1
```

**Expected result:** `Subtotal: 90.00` then `Total: 97.20`.

**Done when:** The script prints the expected totals and you can explain why `int("two")` fails.

[← Back to week 03](../README.md)
