# Week 07 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**What is a hallucination?** → Fluent output that is false or not supported

Models predict likely text, not verified facts.

### Q2 — Answer: D

**About how many English words is 1,000 tokens?** → About 750

A common rule: 1 token ≈ 0.75 words.

### Q3 — Answer: D

**Which temperature is best for data extraction?** → 0–0.3

Low temperature gives more stable output.

### Q4 — Answer: B

**Where do you put the assistant's role and rules?** → The system message

System messages set behavior.

### Q5 — Answer: B

**Why validate LLM JSON with Pydantic?** → Models can return invalid or wrong-shaped JSON

Validation catches bad output before it reaches your systems.

### Q6 — Answer: B

**What is the context window?** → The max tokens of prompt plus output in one request

Long documents may not fit.

### Q7 — Answer: B

**Few-shot prompting means:** → Giving a few examples of input and ideal output in the prompt

Examples show the format and style you want.

### Q8 — Answer: B

**Before sending customer data to a hosted model, you must:** → Check the provider's data-use terms and the customer's rules

Data handling is part of the FDE's job.

### Q9 — Answer: A

**Why does the course use an OpenAI-compatible client for Ollama and Gemini?** → One code path can call several providers

Changing provider becomes a config change.

### Q10 — Answer: B

**A cheap model passes your tests; an expensive one is slightly better. Best default?** → The smallest model that passes the tests, then revisit

Choose with evidence; cost and latency matter.

## Practical — how to grade it

Pass when tickets.jsonl has 10 lines (invalid ones marked), both P1 emails are P1, and the summary shows token totals. Small models may misclassify intent; priority for P1 must be right.
