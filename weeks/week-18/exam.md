# Week 18 exam — Capstone 3: the Brightline Support Copilot

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 18`

## Multiple-choice questions

### Q1. Why should copilot tools call the Orders API instead of the database directly?

- A) Databases cannot be read
- B) Reuse its auth, validation and contract; fewer direct DB credentials
- C) APIs are free
- D) It is slower

### Q2. Streamlit is best for:

- A) Large consumer apps
- B) Mobile apps
- C) Demos, pilots and internal tools
- D) Databases

### Q3. What belongs in 'non-goals' in a design doc?

- A) Things the project will deliberately not do
- B) Bugs
- C) Costs
- D) The team list

### Q4. Why show sources and steps in the UI?

- A) Required by Streamlit
- B) Decoration
- C) Users can verify answers and trust grows
- D) It reduces tokens

### Q5. A quality gate should:

- A) Fail (non-zero exit) when thresholds are missed
- B) Print results only
- C) Skip attacks
- D) Run once a year

### Q6. Which is a good pilot success metric?

- A) Number of models tried
- B) Answer accuracy on the golden set and handover rate
- C) Lines of code
- D) Number of commits

### Q7. RAG vs fine-tuning for policy answers that change monthly:

- A) Fine-tuning, because it updates instantly
- B) RAG, because you update documents without retraining
- C) Neither
- D) Both are identical

### Q8. What should happen when the copilot is not sure?

- A) Hand over to a human with a summary
- B) Crash
- C) Ask the user to search Google
- D) Guess

### Q9. Why include a cost table per provider?

- A) The customer must choose a provider with known cost
- B) To look busy
- C) It replaces evals
- D) Providers require it

### Q10. A CISO asks where chat data goes. You answer with:

- A) The data-flow diagram, provider data terms, retention and masking rules
- B) A promise
- C) The code only
- D) "It's fine"

## Hands-on practical

### Capstone 3 acceptance test

Run the acceptance checklist in `capstones/capstone-3/README.md` from a fresh clone and record evidence in `docs/acceptance.md`.

**Steps:**

1. Fresh clone, start Capstone 2 and the copilot.
2. Run `python evals/run.py`.
3. Run the 5 demo scenarios.
4. Record pass/fail with output.

**Check:**

```bash
cat docs/acceptance.md
```

**Pass when:** All must-have requirements pass with evidence.
