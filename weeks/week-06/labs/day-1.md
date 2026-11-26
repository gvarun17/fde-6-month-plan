# Week 06 · Day 1 (Monday) — pandas basics on customer data · Clean messy data to Parquet

**Goal:** Part A: Explore, join and aggregate the Brightline data with pandas. Part B: Turn `messy_sales.csv` into a clean, typed Parquet file.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — pandas basics on customer data]** Create `~/fde/projects/pipeline` with a venv. `pip install pandas pyarrow`.

2. In a script or the REPL:
   ```python
   import pandas as pd
   D = "/home/YOUR_USER/fde/repo/data"
   o = pd.read_csv(f"{D}/orders.csv", parse_dates=["order_date", "ship_date"])
   c = pd.read_csv(f"{D}/customers.csv")
   i = pd.read_csv(f"{D}/order_items.csv")
   p = pd.read_csv(f"{D}/products.csv")
   m = i.merge(p, on="product_id").merge(o, on="order_id").merge(c, on="customer_id")
   m["revenue"] = m.unit_price * m.quantity * (1 - m.discount)
   print(m.groupby("region")["revenue"].sum().round(2).sort_values(ascending=False))
   ```

3. Run `o.info()` and `p.describe()`. Note the types.

4. Monthly orders: `o.groupby(o.order_date.dt.to_period("M")).size().tail(3)`.

5. **[Part B — Clean messy data to Parquet]** Load all columns as text: `raw = pd.read_csv(path, dtype=str, keep_default_na=False)`.

6. Drop exact duplicates. Clean names with `.str.strip().str.title()`. Replace an empty region with `Unknown`.

7. Parse dates in 3 formats: `pd.to_datetime(df["sale_date"], format="mixed")`.

8. Parse prices (remove `$` and `USD`) and quantities (map `two` → `2`, then `pd.to_numeric(errors="coerce")`).

9. Write `clean_sales.parquet`. Read it back and print `dtypes`.

## Check that it works

```bash
# Part A
python3 explore.py
# Part B
python3 -c "import pandas as pd; d=pd.read_parquet('clean_sales.parquet'); print(len(d), d.quantity.isna().sum(), (d.region=='Unknown').sum(), d.sale_date.dtype)"
```

**Expected result:** Part A: West 3215827.30, South 2454071.02, Central 1936925.46, East 1933778.68 (same as your SQL in week 4). Part B: `580 45 143 datetime64[...]`

**Done when:** Part A: pandas and SQL give the same numbers. Part B: 580 clean rows, 45 missing quantities kept as NaN (not guessed), 143 Unknown regions, real date type.

[← Back to week 06](../README.md)
