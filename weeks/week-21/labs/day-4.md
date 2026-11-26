# Week 21 · Day 4 (Thursday) — Guardrails for PII, topics and grounding

**Goal:** Add managed safety checks to model calls.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. Guardrails are charged per text unit evaluated; this lab uses a few hundred units (cents).

## Steps

1. Create a guardrail: denied topic "Legal advice" (with 2 example phrases), sensitive information filter: **mask** EMAIL and PHONE, a contextual grounding check with a threshold you test (start at 0.7).

2. Create a version of the guardrail. Note its ID and version.

3. Call `apply_guardrail` (bedrock-runtime) on: a text with an email address, a legal question, and an answer that is not supported by its source.

4. Attach the guardrail to your Converse calls with `guardrailConfig`. Run your attack cases and the RAG eval again; note any false blocks.

## Check that it works

```bash
python guardrail_test.py
```

**Expected result:** The email is masked, the legal question is blocked with your message, and the unsupported answer is flagged by the grounding check.

## Clean-up

- Delete the guardrail at the end of Capstone 5 if you no longer need it.

**Done when:** Guardrails work, and you know their false-positive rate on your eval set.

[← Back to week 21](../README.md)
