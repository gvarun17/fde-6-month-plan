# Week 06 exam — Data integration pipelines and Capstone 2

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 6`

## Multiple-choice questions

### Q1. What does ELT mean?

- A) Evaluate, Load, Train
- B) Extract, Load, Transform (transform inside the target)
- C) Extract, Log, Transfer
- D) Encrypt, Load, Test

### Q2. A pipeline is retried after a crash and creates duplicate rows. Which property is missing?

- A) Latency
- B) Idempotency
- C) Scalability
- D) Encryption

### Q3. Which SQL makes a load idempotent in PostgreSQL?

- A) INSERT only
- B) SELECT ... FOR UPDATE
- C) DELETE then forget to insert
- D) INSERT ... ON CONFLICT DO UPDATE

### Q4. What is a watermark in an incremental load?

- A) A checksum
- B) The last loaded point (e.g. max timestamp) to know what is new
- C) A backup
- D) A logo

### Q5. Why compare webhook signatures with `hmac.compare_digest`?

- A) It is faster
- B) It retries
- C) It decodes JSON
- D) It avoids timing attacks

### Q6. Where should the database password live in a twelve-factor app?

- A) In the code with a comment
- B) In the README
- C) In environment variables (or a secret manager)
- D) In the Dockerfile

### Q7. What is `.env.example` for?

- A) A committed template of variable names with fake values
- B) Docker builds
- C) Logs
- D) Real secrets

### Q8. What is the main difference between unit and integration tests?

- A) There is no difference
- B) Integration tests check parts working together with real dependencies
- C) Integration tests never use databases
- D) Unit tests are slower

### Q9. Why run the pipeline as a one-off Compose service?

- A) It runs, finishes, and can be re-run on demand
- B) To expose a port
- C) It must run forever
- D) Compose requires it

### Q10. A good runbook is written for:

- A) The original developer only
- B) Sales
- C) An on-call engineer who does not know the system
- D) Auditors only

## Hands-on practical

### Pipeline command with a run report + Capstone 2 acceptance test

**Part A — Pipeline command with a run report:** Package your week's work as `python -m pipeline run [--full]`. One run: extract CSVs, clean, run quality checks, upsert into Postgres, update the watermark, and print a run summary (rows read, rows loaded, checks failed, duration).

**Part B — Capstone 2 acceptance test:** Run the Capstone 2 acceptance checklist from `capstones/capstone-2/README.md` on a fresh clone and record the results in `docs/acceptance.md`.

**Steps:**

1. (A) Use logging, not print, for progress.
2. (A) Exit code 1 only on critical check failures.
3. (A) Run it twice and show the summaries.
4. (A) Add 3 unit tests for the quality functions (fake DataFrames).
5. (B) Fresh clone into /tmp.
6. (B) `cp .env.example .env`, then `make up && make load`.
7. (B) Run every acceptance command and paste the output.
8. (B) Mark each requirement as Pass or Fail and fix any Fail.

**Check:**

```bash
# Part A
python -m pipeline run --full && python -m pipeline run && pytest -q
# Part B
cat docs/acceptance.md
```

**Pass when:** Part A: The first run loads 5000 rows, the second loads 0, the warning about 171 Same Day rows appears both times, and the tests pass. Part B: Every requirement in the capstone brief is marked Pass with real command output.
