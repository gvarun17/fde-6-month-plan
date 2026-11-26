# Week 15 · Day 3 (Wednesday) — CI with GitHub Actions

**Goal:** Run lint, tests and the eval smoke test on every push.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In your `brightline-copilot` repo create `.github/workflows/ci.yml`:
   ```yaml
   name: ci
   on: [push, pull_request]
   jobs:
     test:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-python@v5
           with: {python-version: "3.12"}
         - run: pip install -r requirements.txt ruff pytest
         - run: ruff check .
         - run: pytest -q tests/unit
         - run: python evals/run.py --retrieval-only   # BM25 retrieval gate, no LLM needed
   ```

2. Add `--retrieval-only` to your eval runner: it checks retrieval metrics only, so CI needs no model.

3. Push. Open the Actions tab. Fix any failure.

4. Protect `main`: Settings → Branches → require the `ci` check to pass before merge.

## Check that it works

```bash
gh run list --limit 1   # or check the Actions tab
```

**Expected result:** The latest run shows `completed success`.

**Done when:** Every push runs lint, tests and the retrieval gate, and main is protected.

[← Back to week 15](../README.md)
