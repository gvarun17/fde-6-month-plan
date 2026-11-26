# Week 09 · Day 4 (Thursday) — Answer evaluation: rules + LLM judge

**Goal:** Score the full RAG answers, not only retrieval.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Write `eval_answers.py`: for each golden question run `rag.answer()`. Rule check 1: answer contains `answer_contains` (case-insensitive). Rule check 2: the expected doc is cited.

2. Write a judge prompt: give question, context, answer; ask for JSON `{"correct": 1-5, "faithful": 1-5, "reason": "..."}`. Validate with Pydantic.

3. Run on all 20. Read 5 judge results by hand. Do you agree?

4. Save `answer_eval.csv` with one row per question.

## Check that it works

```bash
python eval_answers.py && head -5 answer_eval.csv
```

**Expected result:** 20 rows. Rule-check accuracy and the average judge scores are printed.

**Done when:** You have answer metrics and a note on how much you trust the judge.

[← Back to week 09](../README.md)
