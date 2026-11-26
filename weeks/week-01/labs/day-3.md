# Week 01 · Day 3 (Wednesday) — Read CSV files from the terminal

**Goal:** Unzip this course repository and inspect a CSV file with read-only commands.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Move the course zip into `~/fde`. On WSL, Windows files are under `/mnt/c/Users/<you>/Downloads`. Example:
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

## Check that it works

```bash
cd ~/fde/repo && wc -l data/orders.csv data/customers.csv
```

**Expected result:** `5001 data/orders.csv` and `1001 data/customers.csv` (5,000 orders and 1,000 customers plus one header line each).

**Done when:** You can show the header, the first rows and the row count of any CSV file.

[← Back to week 01](../README.md)
