# Week 02 · Day 5 (Friday) — Handle bad customer data · Virtual environment and packages

**Goal:** Part A: Process `messy_sales.csv` without crashing and report the bad rows. Part B: Isolate project packages and record them in requirements.txt.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Handle bad customer data]** Create `clean_qty.py`. Write a function:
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

5. **[Part B — Virtual environment and packages]** In `~/fde/projects/python-basics` run:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   pip install requests rich
   ```

6. Your prompt now starts with `(.venv)`. Run `which python`. It points into `.venv`.

7. Record versions: `pip freeze > requirements.txt`. Look at the file.

8. Use `rich` to print a table of the status counts from lab 1 (`from rich.table import Table`).

9. Add `.venv/` to `.gitignore`. Run `deactivate` when done.

## Check that it works

```bash
# Part A
python3 clean_qty.py
# Part B
source .venv/bin/activate && python -c "import requests, rich; print('ok', requests.__version__)"
```

**Expected result:** Part A: 600 rows in total: 555 good and 45 bad (empty quantity). The 50 `two` values are parsed as 2. Part B: `ok 2.x.x` (a version number).

**Done when:** Part A: The script finishes, reports 45 bad rows, and never crashes. Part B: The packages import inside the venv, `requirements.txt` exists and `.venv/` is ignored by Git.

[← Back to week 02](../README.md)
