# Week 11 · Day 2 (Tuesday) — Clean messy data to Parquet

**Goal:** Turn `messy_sales.csv` into a clean, typed Parquet file.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Load all columns as text: `raw = pd.read_csv(path, dtype=str, keep_default_na=False)`.

2. Drop exact duplicates. Clean names with `.str.strip().str.title()`. Replace an empty region with `Unknown`.

3. Parse dates in 3 formats: `pd.to_datetime(df["sale_date"], format="mixed")`.

4. Parse prices (remove `$` and `USD`) and quantities (map `two` → `2`, then `pd.to_numeric(errors="coerce")`).

5. Write `clean_sales.parquet`. Read it back and print `dtypes`.

## Check that it works

```bash
python3 -c "import pandas as pd; d=pd.read_parquet('clean_sales.parquet'); print(len(d), d.quantity.isna().sum(), (d.region=='Unknown').sum(), d.sale_date.dtype)"
```

**Expected result:** `580 45 143 datetime64[...]`

**Done when:** 580 clean rows, 45 missing quantities kept as NaN (not guessed), 143 Unknown regions, real date type.

[← Back to week 11](../README.md)
