# Week 21 · Day 5 (Friday) — Managed vs custom: a decision memo

**Goal:** Compare Bedrock KB + Guardrails with your custom stack.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on.

## Steps

1. Run `kb_eval.jsonl` and `kb_eval_plus.jsonl` through: (A) your custom pgvector + rerank RAG, (B) the Knowledge Base `Retrieve` + your prompt, (C) `RetrieveAndGenerate`.

2. Measure retrieval hit rate@3, answer accuracy, p95 latency and cost per 1,000 questions.

3. List the control differences: permissions (can B and C filter by role? use metadata filters), chunking control, citations, data location.

4. Write `docs/managed-vs-custom.md`: a recommendation for Brightline with numbers and risks.

## Check that it works

```bash
python eval_rag_variants.py && head -40 docs/managed-vs-custom.md
```

**Expected result:** A table with 3 variants and a clear recommendation (a mixed design is a valid answer).

**Done when:** Your memo explains the trade-offs with your own numbers.

[← Back to week 21](../README.md)
