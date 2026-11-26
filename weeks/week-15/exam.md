# Week 15 exam — RAG quality and evaluation

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 15`

## Multiple-choice questions

### Q1. What is hit rate@3?

- A) 3 hits per second
- B) The share of questions where the right doc is in the top 3 results
- C) The top-3 MRR
- D) The speed of 3 queries

### Q2. If the right result is always at rank 2, MRR is:

- A) 1.0
- B) 0.25
- C) 2.0
- D) 0.5

### Q3. Why keep the golden set fixed while you tune?

- A) So results are comparable between experiments
- B) It is faster
- C) To save disk
- D) Judges need it

### Q4. BM25 is strongest at:

- A) Exact words, IDs and numbers
- B) Paraphrases
- C) Images
- D) Translations

### Q5. What does RRF do?

- A) Merges ranked lists by summing 1/(k + rank)
- B) Rewrites queries
- C) Reduces tokens
- D) Re-trains embeddings

### Q6. Retrieval metrics are low. What should you fix first?

- A) Temperature
- B) The answer prompt
- C) The UI
- D) Chunking, search type or k

### Q7. A weakness of LLM-as-judge is:

- A) It needs no prompt
- B) It can be biased or wrong, so you check samples by hand
- C) It is always free
- D) It is perfectly accurate

### Q8. Good experiment practice:

- A) Change one thing, run the full eval, record results
- B) Change many things at once
- C) Skip latency
- D) Only test 1 question

### Q9. Faithfulness measures:

- A) Whether the answer is supported by the given context
- B) Speed
- C) Token count
- D) Politeness

### Q10. Which belongs in a quality report for a customer?

- A) Only screenshots
- B) The API key
- C) Target, method, results table, chosen setup, known gaps
- D) Raw logs only

## Hands-on practical

### Quality gate in CI style

Write `make eval` (or `python -m evals`) that runs the retrieval and rule-based answer evaluation and **fails** (exit code 1) if hit rate@3 < 0.9 or answer rule accuracy < 0.8 on `kb_eval.jsonl`.

**Steps:**

1. Reuse your harness.
2. Print a one-line summary.
3. Exit with 1 when below the thresholds.
4. Show a failing run by breaking the prompt on purpose, then fix it.

**Check:**

```bash
python -m evals; echo "exit=$?"
```

**Pass when:** A good configuration exits 0; a broken prompt exits 1.
