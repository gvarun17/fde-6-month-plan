# Week 07 exam — LLM fundamentals: models, prompts and structured output

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 7`

## Multiple-choice questions

### Q1. What is a hallucination?

- A) A crash
- B) A slow response
- C) Fluent output that is false or not supported
- D) A token limit error

### Q2. About how many English words is 1,000 tokens?

- A) About 100
- B) About 5,000
- C) Exactly 1,000
- D) About 750

### Q3. Which temperature is best for data extraction?

- A) 2.0
- B) Temperature does not matter
- C) 1.5
- D) 0–0.3

### Q4. Where do you put the assistant's role and rules?

- A) The user message
- B) The system message
- C) The temperature
- D) The URL

### Q5. Why validate LLM JSON with Pydantic?

- A) It reduces tokens
- B) Models can return invalid or wrong-shaped JSON
- C) Models always return perfect JSON
- D) It makes the model faster

### Q6. What is the context window?

- A) The UI window
- B) The max tokens of prompt plus output in one request
- C) The number of users
- D) The time limit

### Q7. Few-shot prompting means:

- A) Low temperature
- B) Giving a few examples of input and ideal output in the prompt
- C) Calling the model few times
- D) Using a small model

### Q8. Before sending customer data to a hosted model, you must:

- A) Translate it
- B) Check the provider's data-use terms and the customer's rules
- C) Compress it
- D) Nothing

### Q9. Why does the course use an OpenAI-compatible client for Ollama and Gemini?

- A) One code path can call several providers
- B) It is the only SDK
- C) It is required by law
- D) It is faster

### Q10. A cheap model passes your tests; an expensive one is slightly better. Best default?

- A) Always the most expensive
- B) The smallest model that passes the tests, then revisit
- C) No model
- D) Random choice

## Hands-on practical

### Email triage CLI

Build `triage.py emails.txt`: read one email per line, extract a `Ticket` for each, and write `tickets.jsonl`. Print a summary: count per intent and per priority, invalid outputs, and total tokens.

**Steps:**

1. Write 10 realistic emails (include 2 P1 and 3 returns).
2. Use your extraction function with one retry.
3. Never crash on one bad output; record it as invalid.
4. Write a short README with the results.

**Check:**

```bash
python triage.py emails.txt && wc -l tickets.jsonl
```

**Pass when:** 10 lines in tickets.jsonl, at most 1 invalid output, and both P1 emails are classified P1.
