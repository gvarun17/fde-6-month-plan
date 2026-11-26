# Week 19 · Day 3 (Wednesday) — Reranking and query rewriting

**Goal:** Improve precision and measure the cost.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier. The reranker model downloads once (about 90 MB) from Hugging Face.

## Steps

1. `pip install sentence-transformers`. Load `CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")`.

2. Pipeline: hybrid retrieve top 20 → `scores = ce.predict([(q, c) for c in candidates])` → keep top 3.

3. Query rewriting: ask the LLM for up to 3 short search queries as JSON; retrieve for each and fuse with RRF.

4. Run the eval on `kb_eval.jsonl` and your harder `kb_eval_plus.jsonl` with 4 settings: base, +rerank, +rewrite, +both. Record hit rate@3, MRR and p95 latency.

## Check that it works

```bash
python eval_retrieval.py --all-settings
```

**Expected result:** A table with 4 settings. Reranking usually helps most on the harder set; rewriting adds an LLM call (latency).

**Done when:** You chose a setting with numbers for quality and latency.

[← Back to week 19](../README.md)
