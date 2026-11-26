# Week 09 · Day 3 (Wednesday) — Hybrid search with RRF

**Goal:** Combine keyword and vector search.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Implement:
   ```python
   def rrf(rank_lists, k=60):
       scores = {}
       for ranks in rank_lists:
           for pos, chunk_id in enumerate(ranks, start=1):
               scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (k + pos)
       return sorted(scores, key=scores.get, reverse=True)
   ```

2. `hybrid_search(q, k)`: take top 10 from BM25 and top 10 from vector, fuse, return top k chunks.

3. Evaluate on both sets. Add the row to your table.

## Check that it works

```bash
python eval_hybrid.py
```

**Expected result:** Hybrid hit rate@3 is equal to or better than the best single method on `kb_eval_plus.jsonl`.

**Done when:** The table has BM25, vector and hybrid rows.

[← Back to week 09](../README.md)
