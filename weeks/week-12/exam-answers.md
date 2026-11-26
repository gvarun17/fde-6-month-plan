# Week 12 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: D

**Where should the database password live in a twelve-factor app?** → In environment variables (or a secret manager)

Config, including secrets, comes from the environment.

### Q2 — Answer: C

**What is `.env.example` for?** → A committed template of variable names with fake values

It documents the needed settings without leaking secrets.

### Q3 — Answer: B

**What is the main difference between unit and integration tests?** → Integration tests check parts working together with real dependencies

Unit = one piece with fakes; integration = real parts together.

### Q4 — Answer: B

**Why run the pipeline as a one-off Compose service?** → It runs, finishes, and can be re-run on demand

Batch jobs start, do work and exit.

### Q5 — Answer: B

**A good runbook is written for:** → An on-call engineer who does not know the system

Clear steps for someone new, under pressure.

### Q6 — Answer: C

**What should a customer demo start with?** → The customer's problem and the result

Lead with value.

### Q7 — Answer: B

**Which file lists short commands like `make up` and `make test`?** → Makefile

Make targets give one command per task.

### Q8 — Answer: B

**What does pydantic-settings do when a required env var is missing?** → Raises a validation error at startup

Fail fast is safer than running with bad config.

### Q9 — Answer: C

**Why include the known Same Day policy gap in the runbook?** → So the operations team knows the warning is expected until the customer decides

Known issues reduce false alarms and keep decisions visible.

### Q10 — Answer: B

**Which is the best evidence of a working delivery?** → A fresh clone starts with one command and tests pass

Reproducibility proves the delivery.

## Practical — how to grade it

All must-have requirements in capstones/capstone-2/README.md must be Pass. Stretch goals are optional. Clean up with `make down` (and `docker compose down -v`).
