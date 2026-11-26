# Week 15 · Day 1 (Monday) — Retrieval metrics: BM25 baseline

**Goal:** Measure keyword retrieval on the golden set.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. `pip install rank-bm25`. Copy `solutions/week-15-rag-eval/retrieval.py` into `ai-lab/` and run it.

2. Read `evaluate()`. Explain hit rate@3 and MRR in your notes with one example.

3. Run with k = 1, 2, 3, 5. Record the results.

4. Write 5 harder questions yourself (paraphrases, no shared keywords, e.g. "I want my money back for a desk I didn't like"). Add them to a copy `kb_eval_plus.jsonl`.

## Check that it works

```bash
python retrieval.py
```

**Expected result:** `chunks: 18` and `BM25: {'questions': 20, 'hit_rate@3': 1.0, 'mrr': 1.0}` with the reference chunker. Your harder questions lower the score.

**Done when:** You have a baseline table for k = 1, 2, 3, 5 on both question sets.

[← Back to week 15](../README.md)
