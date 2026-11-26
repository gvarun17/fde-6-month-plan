# Week 12 exam — Capstone 2: the Brightline Integration Service

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 12`

## Multiple-choice questions

### Q1. Where should the database password live in a twelve-factor app?

- A) In the README
- B) In the code with a comment
- C) In the Dockerfile
- D) In environment variables (or a secret manager)

### Q2. What is `.env.example` for?

- A) Real secrets
- B) Logs
- C) A committed template of variable names with fake values
- D) Docker builds

### Q3. What is the main difference between unit and integration tests?

- A) Integration tests never use databases
- B) Integration tests check parts working together with real dependencies
- C) There is no difference
- D) Unit tests are slower

### Q4. Why run the pipeline as a one-off Compose service?

- A) It must run forever
- B) It runs, finishes, and can be re-run on demand
- C) Compose requires it
- D) To expose a port

### Q5. A good runbook is written for:

- A) The original developer only
- B) An on-call engineer who does not know the system
- C) Sales
- D) Auditors only

### Q6. What should a customer demo start with?

- A) The code
- B) A list of libraries
- C) The customer's problem and the result
- D) The Dockerfile

### Q7. Which file lists short commands like `make up` and `make test`?

- A) requirements.txt
- B) Makefile
- C) .env
- D) compose.yaml

### Q8. What does pydantic-settings do when a required env var is missing?

- A) Generates a random value
- B) Raises a validation error at startup
- C) Ignores it
- D) Uses None silently

### Q9. Why include the known Same Day policy gap in the runbook?

- A) To hide it
- B) It is not needed
- C) So the operations team knows the warning is expected until the customer decides
- D) To blame the customer

### Q10. Which is the best evidence of a working delivery?

- A) A long README
- B) A fresh clone starts with one command and tests pass
- C) Many commits
- D) It works on my laptop

## Hands-on practical

### Capstone 2 acceptance test

Run the Capstone 2 acceptance checklist from `capstones/capstone-2/README.md` on a fresh clone and record the results in `docs/acceptance.md`.

**Steps:**

1. Fresh clone into /tmp.
2. `cp .env.example .env`, then `make up && make load`.
3. Run every acceptance command and paste the output.
4. Mark each requirement as Pass or Fail and fix any Fail.

**Check:**

```bash
cat docs/acceptance.md
```

**Pass when:** Every requirement in the capstone brief is marked Pass with real command output.
