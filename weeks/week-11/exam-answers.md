# Week 11 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: A

**What does ELT mean?** → Extract, Load, Transform (transform inside the target)

ELT loads raw data first and transforms in the warehouse.

### Q2 — Answer: B

**A pipeline is retried after a crash and creates duplicate rows. Which property is missing?** → Idempotency

Idempotent loads give the same result when repeated.

### Q3 — Answer: B

**Which SQL makes a load idempotent in PostgreSQL?** → INSERT ... ON CONFLICT DO UPDATE

Upserts insert or update by key.

### Q4 — Answer: C

**What is a watermark in an incremental load?** → The last loaded point (e.g. max timestamp) to know what is new

The next run loads rows after the watermark.

### Q5 — Answer: B

**Why compare webhook signatures with `hmac.compare_digest`?** → It avoids timing attacks

Constant-time comparison does not leak information through timing.

### Q6 — Answer: C

**A webhook handler should:** → Verify, accept fast (2xx) and process later

Slow handlers cause the sender to time out and retry.

### Q7 — Answer: D

**Why prefer Parquet over CSV for pipelines?** → It stores types and compresses columns

Parquet is typed, compressed and fast to read.

### Q8 — Answer: D

**You find 45 rows with no quantity. Best action?** → Keep them as missing, report them, and ask the customer

Never fix customer data silently.

### Q9 — Answer: B

**What does `0 2 * * *` mean in cron?** → Every day at 02:00

Fields: minute hour day-of-month month day-of-week.

### Q10 — Answer: A

**`pd.to_numeric(s, errors="coerce")` does what with bad values?** → Turns them into NaN

coerce turns unparsable values into NaN.

## Practical — how to grade it

Pass when: idempotent (5000 distinct rows after both runs), the incremental run loads 0, summaries print counts and duration, the warning is visible, and the 3 tests pass without a database.
