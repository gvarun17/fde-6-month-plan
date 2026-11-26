# Week 05 · Day 2 (Tuesday) — Model the data with dataclasses

**Goal:** Load orders as typed objects instead of raw dicts.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `brightline/data.py` add:
   ```python
   from dataclasses import dataclass
   from datetime import date

   @dataclass(frozen=True)
   class Order:
       order_id: int
       order_date: date
       customer_id: int
       ship_mode: str
       status: str

       @property
       def is_open(self) -> bool:
           return self.status == "Shipped"

   def load_orders() -> list[Order]:
       return [Order(int(r["order_id"]), date.fromisoformat(r["order_date"]), int(r["customer_id"]),
                     r["ship_mode"], r["status"]) for r in read_csv("orders.csv")]
   ```

2. In the REPL: `from brightline.data import load_orders; o = load_orders(); o[0]`. See the nice `repr`.

3. Count open orders: `sum(x.is_open for x in o)`.

4. Try `o[0].status = "X"`. A frozen dataclass raises an error. Write in your notes why immutable data is safer.

## Check that it works

```bash
python -c "from brightline.data import load_orders; o=load_orders(); print(len(o), sum(x.is_open for x in o), o[0].order_date.year)"
```

**Expected result:** `5000 311 2024`

**Done when:** Orders load as dataclass objects with real `date` values.

[← Back to week 05](../README.md)
