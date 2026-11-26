# Week 11 · Day 1 (Monday) — pandas basics on customer data

**Goal:** Explore, join and aggregate the Brightline data with pandas.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `~/fde/projects/pipeline` with a venv. `pip install pandas pyarrow`.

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

## Check that it works

```bash
python3 explore.py
```

**Expected result:** West 3215827.30, South 2454071.02, Central 1936925.46, East 1933778.68 (same as your SQL in week 8).

**Done when:** pandas and SQL give the same numbers.

[← Back to week 11](../README.md)
