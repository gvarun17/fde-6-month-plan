# Week 08 · Day 1 (Monday) — Embeddings and cosine similarity by hand

**Goal:** See that similar meaning gives similar vectors.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. In `ai-lab`, `pip install numpy`. Use `embed()` from `llm.py`.

2. Embed 4 sentences: "return a chair", "send back furniture", "reset my password", "refund for a desk".

3. Write `cosine(a, b) = a·b / (|a| |b|)` with numpy. Print the 4×4 similarity table.

4. Check the vector length: `len(vec)` (768 for nomic-embed-text).

## Check that it works

```bash
python similarity.py
```

**Expected result:** "return a chair" is closer to "send back furniture" and "refund for a desk" than to "reset my password".

**Done when:** Your table shows the expected ordering.

[← Back to week 08](../README.md)
