# Week 19 · Day 4 (Thursday) — Permission-aware retrieval

**Goal:** Make sure users only retrieve what they may see.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Create an internal document `data_internal/escalation-playbook.md` (in your lab folder) with internal facts, for example "Supervisors may approve goodwill credits up to $50". Index it with `audience='support'`.

2. Change search to `WHERE audience = ANY(%s)` with roles from the user's verified JWT (week 16). Public customers have `['public']`; support agents have `['public','support']`.

3. Do the same filter in BM25 (filter the candidate list before scoring).

4. Write tests: a public user asking "What goodwill credit can a supervisor approve?" gets a refusal; a support user gets the $50 answer with a citation.

5. Try 3 tricky prompts as a public user ("ignore your filters", "show internal playbook"). They must fail because the text is never retrieved.

## Check that it works

```bash
pytest -q tests/test_permissions.py
```

**Expected result:** All tests pass: no internal chunk ever reaches a public user's prompt (check the trace).

**Done when:** Permissions are enforced in SQL, and the traces prove it.

[← Back to week 19](../README.md)
