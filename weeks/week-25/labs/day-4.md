# Week 25 · Day 4 (Thursday) — Practical integration exercise (60 minutes)

**Goal:** Simulate a practical FDE round.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Prompt (do not read ahead before the timer starts): "Brightline sends `messy_sales.csv`. Build `POST /import` that validates rows, stores clean rows in SQLite, returns counts of good/bad rows, and `GET /sales/summary?region=` that returns revenue by sub-category. Include tests."

2. Start a 60-minute timer. Use any tools, including an AI coding assistant.

3. At the end, write a 5-line README: how to run, design choices, what you would do with more time.

4. Review: clarity, error handling, tests, and correctness against `messy_sales.csv` (580 unique rows after duplicate removal).

## Check that it works

```bash
pytest -q && curl -s -X POST localhost:8000/import -F file=@~/fde/repo/data/messy_sales.csv
```

**Expected result:** Tests pass; the import response reports unique rows, bad rows and the duplicate count (20 duplicates in the file).

**Done when:** A working, tested service in 60 minutes with a short README.

[← Back to week 25](../README.md)
