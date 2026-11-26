# Week 07 · Day 3 (Wednesday) — Prompt engineering for a support answer

**Goal:** Improve a prompt step by step and compare results.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Write `prompts.py` with prompt v1: user message only: "Can I return a chair after 20 days?" Run it 3 times.

2. v2: add a system message: role, "answer only from the policy", and paste `data/kb/returns-policy.md` inside `<policy>` tags.

3. v3: add output rules: max 2 sentences, quote the rule, say "I don't know" if the policy does not answer.

4. v4: add 2 few-shot examples (question → ideal answer).

5. Save a table in `prompt_log.md`: version, answer, correct (yes/no). v3 and v4 must say the chair window is 14 days, so 20 days is too late.

## Check that it works

```bash
python prompts.py v4
```

**Expected result:** An answer that says furniture can be returned within 14 days, so a return after 20 days is not accepted.

**Done when:** `prompt_log.md` shows the improvement from v1 to v4.

[← Back to week 07](../README.md)
