# Week 13 · Day 5 (Friday) — Compare models on cost and quality

**Goal:** Make a small, evidence-based model choice.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money. The Bedrock option needs an AWS account (week 19) and costs a few cents.

## Steps

1. Create `compare.py`: run your 5 extraction emails on 2 models (for example `llama3.2:3b` and `qwen2.5:7b`, or local vs Gemini).

2. For each model record: valid JSON rate, correct priority rate, average latency, total tokens.

3. Estimate monthly cost for 10,000 emails per month with a hosted model: tokens × price per million tokens (use the provider's pricing page).

4. Write a 5-line recommendation in `model_choice.md` as if for the Brightline CTO.

## Check that it works

```bash
python compare.py && cat model_choice.md
```

**Expected result:** A table with 2 models and 4 metrics, and a recommendation that names a model and gives a reason.

**Done when:** Your recommendation uses numbers, not opinions.

[← Back to week 13](../README.md)
