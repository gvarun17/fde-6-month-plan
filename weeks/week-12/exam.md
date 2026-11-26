# Week 12 exam — Capstone 3: the Brightline Support Copilot

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 12`

## Multiple-choice questions

### Q1. Why should copilot tools call the Orders API instead of the database directly?

- A) APIs are free
- B) Databases cannot be read
- C) It is slower
- D) Reuse its auth, validation and contract; fewer direct DB credentials

### Q2. Streamlit is best for:

- A) Large consumer apps
- B) Databases
- C) Demos, pilots and internal tools
- D) Mobile apps

### Q3. What belongs in 'non-goals' in a design doc?

- A) The team list
- B) Things the project will deliberately not do
- C) Costs
- D) Bugs

### Q4. Why show sources and steps in the UI?

- A) Decoration
- B) Users can verify answers and trust grows
- C) It reduces tokens
- D) Required by Streamlit

### Q5. A quality gate should:

- A) Print results only
- B) Fail (non-zero exit) when thresholds are missed
- C) Run once a year
- D) Skip attacks

### Q6. Which is a good pilot success metric?

- A) Number of commits
- B) Number of models tried
- C) Answer accuracy on the golden set and handover rate
- D) Lines of code

### Q7. RAG vs fine-tuning for policy answers that change monthly:

- A) Fine-tuning, because it updates instantly
- B) RAG, because you update documents without retraining
- C) Neither
- D) Both are identical

### Q8. What should happen when the copilot is not sure?

- A) Crash
- B) Hand over to a human with a summary
- C) Ask the user to search Google
- D) Guess

### Q9. Why include a cost table per provider?

- A) It replaces evals
- B) Providers require it
- C) The customer must choose a provider with known cost
- D) To look busy

### Q10. A CISO asks where chat data goes. You answer with:

- A) A promise
- B) The data-flow diagram, provider data terms, retention and masking rules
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
