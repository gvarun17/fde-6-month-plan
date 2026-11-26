# Week 04 · Day 5 (Friday) — Virtual environment and packages

**Goal:** Isolate project packages and record them in requirements.txt.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `~/fde/projects/python-basics` run:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   pip install requests rich
   ```

2. Your prompt now starts with `(.venv)`. Run `which python`. It points into `.venv`.

3. Record versions: `pip freeze > requirements.txt`. Look at the file.

4. Use `rich` to print a table of the status counts from lab 1 (`from rich.table import Table`).

5. Add `.venv/` to `.gitignore`. Run `deactivate` when done.

## Check that it works

```bash
source .venv/bin/activate && python -c "import requests, rich; print('ok', requests.__version__)"
```

**Expected result:** `ok 2.x.x` (a version number).

**Done when:** The packages import inside the venv, `requirements.txt` exists and `.venv/` is ignored by Git.

[← Back to week 04](../README.md)
