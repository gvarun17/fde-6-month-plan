# Week 04 · Day 3 (Wednesday) — Read CSV, write JSON

**Goal:** Produce a JSON summary file that another system could read.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `summary.py`. Use `csv.DictReader` on `customers.csv`. Build `{region: count}` and `{segment: count}`.

2. Write the result:
   ```python
   import json
   summary = {"customers": total, "by_region": by_region, "by_segment": by_segment}
   with open("summary.json", "w") as f:
       json.dump(summary, f, indent=2, sort_keys=True)
   ```

3. Read it back with `json.load` and print `summary["by_region"]["West"]`.

4. Pretty-print the file from the terminal with `python3 -m json.tool summary.json`.

## Check that it works

```bash
python3 -m json.tool summary.json
```

**Expected result:** `customers: 1000`, regions Central 202 / East 209 / South 253 / West 336, segments Consumer 521 / Corporate 311 / Home Office 168.

**Done when:** `summary.json` is valid JSON and all numbers match.

[← Back to week 04](../README.md)
