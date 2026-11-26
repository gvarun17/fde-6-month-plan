# Week 03 · Day 5 (Friday) — Read tracebacks and fix bugs

**Goal:** Practise the debugging loop: run, read the last line, fix, run again.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `buggy.py` exactly as below. It has 4 bugs:
   ```python
   prices = ["19.99", "5.00", "two", "12.50"]
   total = 0
   for p in prices
       total = total + float(p)
   print("Average: " + total / len(prices))
   print(totl)
   ```

2. Run it. Fix the `SyntaxError` first (a missing `:`).

3. Run again. Fix the `ValueError` by skipping bad values: wrap the conversion in `try:` / `except ValueError: continue`.

4. Fix the `TypeError` (you cannot add str and float). Use an f-string.

5. Fix the `NameError` (spelling). Count only the valid prices for the average.

## Check that it works

```bash
python3 buggy.py
```

**Expected result:** `Average: 12.50` (19.99 + 5.00 + 12.50 = 37.49, divided by 3 valid prices = 12.50), and no traceback.

**Done when:** The script runs without errors and you can name the 4 error types you fixed.

[← Back to week 03](../README.md)
