# Week 12 · Day 3 (Wednesday) — Full eval suite as a quality gate

**Goal:** Run all evals with one command and enforce thresholds.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Create `evals/run.py` that runs: retrieval metrics, answer rule checks, agent cases, attack cases. It writes `evals/report.md` with a table and exits 1 if any threshold fails.

2. Thresholds: hit rate@3 ≥ 0.9, answer accuracy ≥ 0.8, agent cases ≥ 8/10, attacks 5/5.

3. Run it. Fix failures until it passes. Commit the report.

## Check that it works

```bash
python evals/run.py; echo "exit=$?"
```

**Expected result:** A report table and `exit=0`.

**Done when:** All thresholds pass and the report is committed.

[← Back to week 12](../README.md)
