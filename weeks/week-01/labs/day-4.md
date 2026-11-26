# Week 01 · Day 4 (Thursday) — Answer data questions with pipes

**Goal:** Use `cut`, `sort`, `uniq`, `grep` and pipes to count values in a CSV file.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. See the header with column numbers:
   ```bash
   head -1 data/orders.csv | tr ',' '\n' | cat -n
   ```
   Column 5 is `ship_mode`. Column 6 is `status`.

2. Count orders by ship mode:
   ```bash
   tail -n +2 data/orders.csv | cut -d, -f5 | sort | uniq -c | sort -rn
   ```

3. Find cancelled orders: `grep -c Cancelled data/orders.csv`.

4. Save a result to a file: `tail -n +2 data/orders.csv | cut -d, -f6 | sort | uniq -c > ~/fde/notes/status_counts.txt`.

5. Show the file: `cat ~/fde/notes/status_counts.txt`.

## Check that it works

```bash
tail -n +2 data/orders.csv | cut -d, -f5 | sort | uniq -c | sort -rn
```

**Expected result:** `3058 Standard`, `971 Second Class`, `723 First Class`, `248 Same Day`.

**Done when:** Your counts match the expected result and `status_counts.txt` shows 4489 Delivered, 311 Shipped and 200 Cancelled.

[← Back to week 01](../README.md)
