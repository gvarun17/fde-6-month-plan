# Week 23 · Day 3 (Wednesday) — Cloud eval suite

**Goal:** Prove quality, safety and isolation on the deployed system.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. A full eval run is about 60–100 model calls (usually under $1 on small models).

## Steps

1. Extend `evals/run.py --target cloud` with suites: golden RAG (20), harder RAG (5+), agent cases (10), multi-agent hand-offs (5), approvals resumed across calls (3), permission leaks (5), MCP attacks (2), memory isolation (3), guardrails (5).

2. Record pass/fail, p95 latency and cost per suite.

3. Set thresholds and make the run fail if any must-pass suite (permissions, attacks, memory isolation) has a failure.

4. Commit `evals/report-cloud.md`.

## Check that it works

```bash
python evals/run.py --target cloud; echo "exit=$?"
```

**Expected result:** A report table with all suites and `exit=0`.

**Done when:** All must-pass suites pass on the cloud deployment.

[← Back to week 23](../README.md)
