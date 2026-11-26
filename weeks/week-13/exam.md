# Week 13 exam — LLM fundamentals: models, prompts and structured output

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 13`

## Multiple-choice questions

### Q1. What is a hallucination?

- A) A slow response
- B) A token limit error
- C) Fluent output that is false or not supported
- D) A crash

### Q2. About how many English words is 1,000 tokens?

- A) About 5,000
- B) About 100
- C) About 750
- D) Exactly 1,000

### Q3. Which temperature is best for data extraction?

- A) 0–0.3
- B) Temperature does not matter
- C) 1.5
- D) 2.0

### Q4. Where do you put the assistant's role and rules?

- A) The URL
- B) The user message
- C) The system message
- D) The temperature

### Q5. Why validate LLM JSON with Pydantic?

- A) Models always return perfect JSON
- B) It makes the model faster
- C) It reduces tokens
- D) Models can return invalid or wrong-shaped JSON

### Q6. What is the context window?

- A) The max tokens of prompt plus output in one request
- B) The UI window
- C) The time limit
- D) The number of users

### Q7. Few-shot prompting means:

- A) Using a small model
- B) Low temperature
- C) Calling the model few times
- D) Giving a few examples of input and ideal output in the prompt

### Q8. Before sending customer data to a hosted model, you must:

- A) Check the provider's data-use terms and the customer's rules
- B) Nothing
- C) Compress it
- D) Translate it

### Q9. Why does the course use an OpenAI-compatible client for Ollama and Gemini?

- A) It is required by law
- B) It is faster
- C) One code path can call several providers
- D) It is the only SDK

### Q10. A cheap model passes your tests; an expensive one is slightly better. Best default?

- A) Always the most expensive
- B) Random choice
- C) No model
- D) The smallest model that passes the tests, then revisit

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
