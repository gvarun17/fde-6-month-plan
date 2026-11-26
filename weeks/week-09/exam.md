# Week 09 exam — RAG quality and evaluation

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 9`

## Multiple-choice questions

### Q1. What is hit rate@3?

- A) The share of questions where the right doc is in the top 3 results
- B) The speed of 3 queries
- C) 3 hits per second
- D) The top-3 MRR

### Q2. If the right result is always at rank 2, MRR is:

- A) 1.0
- B) 0.5
- C) 0.25
- D) 2.0

### Q3. Why keep the golden set fixed while you tune?

- A) So results are comparable between experiments
- B) Judges need it
- C) It is faster
- D) To save disk

### Q4. BM25 is strongest at:

- A) Paraphrases
- B) Exact words, IDs and numbers
- C) Translations
- D) Images

### Q5. What does RRF do?

- A) Re-trains embeddings
- B) Rewrites queries
- C) Merges ranked lists by summing 1/(k + rank)
- D) Reduces tokens

### Q6. Retrieval metrics are low. What should you fix first?

- A) The UI
- B) Temperature
- C) Chunking, search type or k
- D) The answer prompt

### Q7. A weakness of LLM-as-judge is:

- A) It can be biased or wrong, so you check samples by hand
- B) It is always free
- C) It is perfectly accurate
- D) It needs no prompt

### Q8. Good experiment practice:

- A) Only test 1 question
- B) Skip latency
- C) Change one thing, run the full eval, record results
- D) Change many things at once

### Q9. Faithfulness measures:

- A) Speed
- B) Token count
- C) Politeness
- D) Whether the answer is supported by the given context

### Q10. Which belongs in a quality report for a customer?

- A) Target, method, results table, chosen setup, known gaps
- B) Only screenshots
- C) The API key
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
