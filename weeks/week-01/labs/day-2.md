# Week 01 · Day 2 (Tuesday) — Read CSV files from the terminal · Answer data questions with pipes

**Goal:** Part A: Unzip this course repository and inspect a CSV file with read-only commands. Part B: Use `cut`, `sort`, `uniq`, `grep` and pipes to count values in a CSV file.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Read CSV files from the terminal]** Move the course zip into `~/fde`. On WSL, Windows files are under `/mnt/c/Users/<you>/Downloads`. Example:
   ```bash
   cp /mnt/c/Users/<you>/Downloads/fde-6-month-plan.zip ~/fde/
   ```

2. Install unzip if needed (`sudo apt install -y unzip`), then:
   ```bash
   cd ~/fde
   unzip fde-6-month-plan.zip
   mv fde-6-month-plan repo
   cd repo
   ls
   ```

3. Look at the first 5 lines of a file: `head -5 data/orders.csv`.

4. Look at the last 3 lines: `tail -3 data/orders.csv`.

5. Count lines: `wc -l data/orders.csv`. Remember: one line is the header.

6. Page through a long file with `less data/customers.csv`. Press `q` to quit.

7. **[Part B — Answer data questions with pipes]** See the header with column numbers:
   ```bash
   head -1 data/orders.csv | tr ',' '\n' | cat -n
   ```
   Column 5 is `ship_mode`. Column 6 is `status`.

8. Count orders by ship mode:
   ```bash
   tail -n +2 data/orders.csv | cut -d, -f5 | sort | uniq -c | sort -rn
   ```

9. Find cancelled orders: `grep -c Cancelled data/orders.csv`.

10. Save a result to a file: `tail -n +2 data/orders.csv | cut -d, -f6 | sort | uniq -c > ~/fde/notes/status_counts.txt`.

11. Show the file: `cat ~/fde/notes/status_counts.txt`.

## Check that it works

```bash
# Part A
cd ~/fde/repo && wc -l data/orders.csv data/customers.csv
# Part B
tail -n +2 data/orders.csv | cut -d, -f5 | sort | uniq -c | sort -rn
```

**Expected result:** Part A: `5001 data/orders.csv` and `1001 data/customers.csv` (5,000 orders and 1,000 customers plus one header line each). Part B: `3058 Standard`, `971 Second Class`, `723 First Class`, `248 Same Day`.

**Done when:** Part A: You can show the header, the first rows and the row count of any CSV file. Part B: Your counts match the expected result and `status_counts.txt` shows 4489 Delivered, 311 Shipped and 200 Cancelled.

[← Back to week 01](../README.md)
