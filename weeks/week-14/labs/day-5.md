# Week 14 · Day 5 (Friday) — Refuse when the answer is not in the documents

**Goal:** Stop the model from guessing.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Ask 3 out-of-scope questions: "Do you sell printers in Germany?", "What is the CEO's phone number?", "Which stock should I buy?".

2. If the model guesses, strengthen the rule and add one few-shot example of a refusal.

3. Add a code-level guard: if the best chunk distance is worse than a threshold (find it by testing), return the refusal without calling the LLM.

4. Log each question, sources, distances and answer to `rag_log.jsonl`.

## Check that it works

```bash
python rag.py "What is the CEO's phone number?"
```

**Expected result:** "I don't know based on Brightline's policies." (or a very close refusal) and no invented number.

**Done when:** All 3 out-of-scope questions are refused and the log file has one line per question.

[← Back to week 14](../README.md)
