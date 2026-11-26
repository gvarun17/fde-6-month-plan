# Week 02 · Day 1 (Monday) — REPL and your first script · Types, conversion and f-strings

**Goal:** Part A: Run Python interactively and run a script that reads input. Part B: Calculate a price with discount and tax from command-line arguments.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — REPL and your first script]** Install the VS Code **Python** extension (by Microsoft).

2. Open the REPL: `python3`. Type `2 + 3`, `10 / 4`, `10 // 4`, `10 % 4`, `2 ** 10`. Type `exit()` to leave.

3. Create the folder `~/fde/projects/python-basics` and open it in VS Code: `code ~/fde/projects/python-basics`.

4. Create `hello.py`:
   ```python
   name = input("What is your name? ")
   print(f"Hello, {name}!")
   ```

5. Run it: `python3 hello.py`. Type your name.

6. **[Part B — Types, conversion and f-strings]** Create `price_calc.py`:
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

7. Run `python3 price_calc.py 100 1 0.1`.

8. In the REPL, test conversions: `int("7")`, `float("7.5")`, `str(42)`, `int("two")`. Read the error of the last one.

9. Change TAX to `0.1` and run again. Change it back.

## Check that it works

```bash
# Part A
cd ~/fde/projects/python-basics && echo Ana | python3 hello.py
# Part B
python3 price_calc.py 100 1 0.1
```

**Expected result:** Part A: `What is your name? Hello, Ana!` Part B: `Subtotal: 90.00` then `Total: 97.20`.

**Done when:** Part A: The REPL works and `hello.py` greets you by name. Part B: The script prints the expected totals and you can explain why `int("two")` fails.

[← Back to week 02](../README.md)
