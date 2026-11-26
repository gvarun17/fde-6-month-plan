# Week 21 · Day 1 (Monday) — Pick a Bedrock model with evidence

**Goal:** Compare 2–3 Bedrock models on your extraction and RAG tasks.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. About 100 short calls on small models usually cost well under $0.50.

## Steps

1. In the Bedrock console, list text models available in your region. Pick 2–3 small/medium ones (for example an Amazon Nova model and one other provider's small model). Note their price per million input/output tokens.

2. Extend `llm.py` so `LLM_MODEL` can be any Bedrock model ID or inference profile ID.

3. Run your week 7 extraction tests and your RAG answer eval (with your own retrieval) on each model.

4. Record valid-JSON rate, answer accuracy, p95 latency and cost per 1,000 requests in `bedrock_models.md`.

## Check that it works

```bash
python compare_bedrock.py && cat bedrock_models.md
```

**Expected result:** A table with 2–3 Bedrock models × 4 metrics and a recommendation.

## Clean-up

- No resources stay running. Check Billing after 24 hours.

**Done when:** You picked a model with numbers, including cost.

[← Back to week 21](../README.md)
