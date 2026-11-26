# Week 15 · Day 5 (Friday) — Run experiments and write a quality report

**Goal:** Improve the system with evidence.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Run 3 experiments, one change each: (a) chunk size 30 vs 60 vs 120 words, (b) k = 2 vs 4, (c) prompt with vs without few-shot refusal example.

2. For each, record retrieval metrics, answer accuracy, average latency and tokens.

3. Pick the best configuration. Commit it with the results.

4. Write `docs/rag-quality-report.md` for the Brightline support lead: target, method, results table, chosen setup, known gaps, next steps.

## Check that it works

```bash
cat docs/rag-quality-report.md | head -40
```

**Expected result:** A report with a results table of at least 4 configurations and a clear recommendation.

**Done when:** The report explains the choice with numbers and lists known gaps.

[← Back to week 15](../README.md)
