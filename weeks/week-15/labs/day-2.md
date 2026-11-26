# Week 15 · Day 2 (Tuesday) — Vector retrieval metrics

**Goal:** Measure your Chroma search with the same harness.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Write `vector_search(q, k)` that returns chunks from Chroma in the same format as the BM25 search.

2. Run `evaluate(vector_search, k)` for k = 1, 3, 5 on both sets.

3. Compare with BM25 in a table. Which questions does each method miss? Print them.

## Check that it works

```bash
python eval_vector.py
```

**Expected result:** A table with BM25 and vector results. Vector search usually does better on paraphrases; BM25 does better on exact numbers.

**Done when:** You can name at least one question that only BM25 gets right and one that only vector gets right (or explain why there are none).

[← Back to week 15](../README.md)
