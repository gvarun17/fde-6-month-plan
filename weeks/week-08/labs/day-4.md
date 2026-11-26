# Week 08 · Day 4 (Thursday) — RAG answers with citations

**Goal:** Generate grounded answers that cite sources.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Create `rag.py` with `answer(question, k=3)`: retrieve chunks, then build the prompt:
   ```text
   SYSTEM: You are Brightline's support assistant. Use ONLY the context.
   Cite sources like [returns-policy.md]. If the context does not contain the answer,
   say "I don't know based on Brightline's policies." Max 3 sentences.
   USER: <context>
   [returns-policy.md] ...
   [shipping-policy.md] ...
   </context>
   Question: ...
   ```

2. Return a dict: `answer`, `sources` (list of docs), `chunks_used`.

3. Ask 5 questions from `data/kb_eval.jsonl`. Check that each answer has a citation.

## Check that it works

```bash
python rag.py "Who must approve a 30% discount?"
```

**Expected result:** An answer that says a sales manager must approve, with the citation `[discounts-and-pricing.md]`.

**Done when:** All 5 answers contain at least one correct citation.

[← Back to week 08](../README.md)
