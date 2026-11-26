# Week 06 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What does ELT mean?** → Extract, Load, Transform (transform inside the target)

ELT loads raw data first and transforms in the warehouse.

### Q2 — Answer: B

**A pipeline is retried after a crash and creates duplicate rows. Which property is missing?** → Idempotency

Idempotent loads give the same result when repeated.

### Q3 — Answer: D

**Which SQL makes a load idempotent in PostgreSQL?** → INSERT ... ON CONFLICT DO UPDATE

Upserts insert or update by key.

### Q4 — Answer: B

**What is a watermark in an incremental load?** → The last loaded point (e.g. max timestamp) to know what is new

The next run loads rows after the watermark.

### Q5 — Answer: D

**Why compare webhook signatures with `hmac.compare_digest`?** → It avoids timing attacks

Constant-time comparison does not leak information through timing.

### Q6 — Answer: C

**Where should the database password live in a twelve-factor app?** → In environment variables (or a secret manager)

Config, including secrets, comes from the environment.

### Q7 — Answer: A

**What is `.env.example` for?** → A committed template of variable names with fake values

It documents the needed settings without leaking secrets.

### Q8 — Answer: B

**What is the main difference between unit and integration tests?** → Integration tests check parts working together with real dependencies

Unit = one piece with fakes; integration = real parts together.

### Q9 — Answer: A

**Why run the pipeline as a one-off Compose service?** → It runs, finishes, and can be re-run on demand

Batch jobs start, do work and exit.

### Q10 — Answer: C

**A good runbook is written for:** → An on-call engineer who does not know the system

Clear steps for someone new, under pressure.

## Practical — how to grade it

**Part A:** Pass when: idempotent (5000 distinct rows after both runs), the incremental run loads 0, summaries print counts and duration, the warning is visible, and the 3 tests pass without a database.

**Part B:** All must-have requirements in capstones/capstone-2/README.md must be Pass. Stretch goals are optional. Clean up with `make down` (and `docker compose down -v`).
