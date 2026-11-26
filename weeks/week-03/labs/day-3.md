# Week 03 · Day 3 (Wednesday) — Decisions: the shipping fee rules

**Goal:** Turn Brightline's shipping policy into code with if / elif / else.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Read `~/fde/repo/data/kb/shipping-policy.md`.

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

## Check that it works

```bash
python3 shipping_fee.py Standard 300; python3 shipping_fee.py Standard 100; python3 shipping_fee.py "Same Day" 50
```

**Expected result:** `Fee: 0.00`, `Fee: 9.95`, `Fee: 39.95`.

**Done when:** All four runs give the right output and the unknown mode exits with code 1.

[← Back to week 03](../README.md)
