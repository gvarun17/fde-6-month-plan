# Week 01 · Day 5 (Friday) — Install Python and SQLite, build the database

**Goal:** Install the core tools and create the course database `data/shop.db`.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **Ubuntu/WSL:** `sudo apt install -y python3 python3-pip python3-venv sqlite3 git`.
   **macOS:** install Homebrew from https://brew.sh, then `brew install python sqlite git`.

2. Check versions: `python3 --version`, `sqlite3 --version`, `git --version`.

3. (Optional) Make the data again from the script. It gives the same data every time:
   ```bash
   cd ~/fde/repo
   python3 scripts/make_data.py
   ```

4. Build the SQLite database from the CSV files:
   ```bash
   python3 scripts/build_db.py
   ```

5. Ask the database a question:
   ```bash
   sqlite3 data/shop.db "SELECT status, COUNT(*) FROM orders GROUP BY status;"
   ```

## Check that it works

```bash
sqlite3 data/shop.db "SELECT COUNT(*) FROM orders;"
```

**Expected result:** `5000`

**Done when:** Python 3, SQLite and Git print a version, and the database returns 5000 orders.

[← Back to week 01](../README.md)
