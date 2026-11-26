# Week 04 · Day 4 (Thursday) — Handle bad customer data

**Goal:** Process `messy_sales.csv` without crashing and report the bad rows.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `clean_qty.py`. Write a function:
   ```python
   WORDS = {"one": 1, "two": 2, "three": 3}

   def parse_qty(text: str) -> int:
       text = text.strip().lower()
       if text.isdigit():
           return int(text)
       if text in WORDS:
           return WORDS[text]
       raise ValueError(f"bad quantity: {text!r}")
   ```

2. Loop over all rows of `messy_sales.csv`. Call `parse_qty` inside `try/except ValueError`. Count good rows and bad rows. Save bad rows in a list.

3. Write a second function `parse_price(text)` that removes `$` and `USD` and returns a float.

4. Print: good rows, bad rows, and the first 3 bad rows.

## Check that it works

```bash
python3 clean_qty.py
```

**Expected result:** 600 rows in total: 555 good and 45 bad (empty quantity). The 50 `two` values are parsed as 2.

**Done when:** The script finishes, reports 45 bad rows, and never crashes.

[← Back to week 04](../README.md)
