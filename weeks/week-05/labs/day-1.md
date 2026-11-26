# Week 05 · Day 1 (Monday) — Create the brightline package

**Goal:** Move your week 4 code into a package with modules.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create the project:
   ```bash
   mkdir -p ~/fde/projects/brightline-tools/{brightline,tests}
   cd ~/fde/projects/brightline-tools
   touch brightline/__init__.py
   python3 -m venv .venv && source .venv/bin/activate
   pip install pytest ruff
   git init
   ```

2. Create `brightline/data.py` with `DATA_DIR = Path.home() / "fde/repo/data"` and a function `read_csv(name) -> list[dict]` that uses `csv.DictReader`.

3. Create `brightline/metrics.py` with `line_revenue()` and `status_counts(orders)` (returns a dict).

4. Create `brightline/report.py` that prints the status counts. Run `python -m brightline.report`.

5. Commit: `git add . && git commit -m "Create brightline package"` (add `.venv/` to `.gitignore` first).

## Check that it works

```bash
cd ~/fde/projects/brightline-tools && python -m brightline.report
```

**Expected result:** The three status counts: Delivered 4489, Shipped 311, Cancelled 200.

**Done when:** The package runs with `python -m` and the code is in Git.

[← Back to week 05](../README.md)
