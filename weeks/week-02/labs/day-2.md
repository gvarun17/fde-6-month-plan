# Week 02 · Day 2 (Tuesday) — Decisions: the shipping fee rules · Loops over a customer file

**Goal:** Part A: Turn Brightline's shipping policy into code with if / elif / else. Part B: Read `orders.csv` line by line and count values with a loop.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Decisions: the shipping fee rules]** Read `~/fde/repo/data/kb/shipping-policy.md`.

2. Create `shipping_fee.py`:
   ```python
   import sys

   mode = sys.argv[1]
   order_total = float(sys.argv[2])

   if mode == "Standard":
       fee = 0.0 if order_total > 250 else 9.95
   elif mode == "Second Class":
       fee = 14.95
   elif mode == "First Class":
       fee = 24.95
   elif mode == "Same Day":
       fee = 39.95
   else:
       print(f"Unknown ship mode: {mode}")
       sys.exit(1)

   print(f"Fee: {fee:.2f}")
   ```

3. Run it with `"Standard" 300`, `"Standard" 100`, `"Same Day" 50` and `"Drone" 10`.

4. Check the exit code after the last run: `echo $?` prints `1`.

5. **[Part B — Loops over a customer file]** Create `count_cancelled.py`:
   ```python
   path = "/home/YOUR_USER/fde/repo/data/orders.csv"   # change YOUR_USER

   count = 0
   total = 0
   with open(path) as f:
       next(f)                      # skip the header line
       for line in f:
           parts = line.strip().split(",")
           total += 1
           if parts[5] == "Cancelled":
               count += 1

   print(f"Cancelled: {count} of {total} ({count / total:.1%})")
   ```

6. Run it. Then change the code to also count orders where `parts[1]` starts with `"2025"` (use `.startswith`).

7. Write a `while` loop that prints 5, 4, 3, 2, 1, `Go!`.

8. Use `for i in range(1, 6):` to print the first 5 order lines only. Use `break`.

## Check that it works

```bash
# Part A
python3 shipping_fee.py Standard 300; python3 shipping_fee.py Standard 100; python3 shipping_fee.py "Same Day" 50
# Part B
python3 count_cancelled.py
```

**Expected result:** Part A: `Fee: 0.00`, `Fee: 9.95`, `Fee: 39.95`. Part B: `Cancelled: 200 of 5000 (4.0%)` and, after your change, 2847 orders in 2025.

**Done when:** Part A: All four runs give the right output and the unknown mode exits with code 1. Part B: Your script prints 200 cancelled orders and 2847 orders in 2025.

[← Back to week 02](../README.md)
