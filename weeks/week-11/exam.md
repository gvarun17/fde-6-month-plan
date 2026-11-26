# Week 11 exam — Data integration: pipelines, quality checks and webhooks

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 11`

## Multiple-choice questions

### Q1. What does ELT mean?

- A) Extract, Load, Transform (transform inside the target)
- B) Evaluate, Load, Train
- C) Encrypt, Load, Test
- D) Extract, Log, Transfer

### Q2. A pipeline is retried after a crash and creates duplicate rows. Which property is missing?

- A) Encryption
- B) Idempotency
- C) Scalability
- D) Latency

### Q3. Which SQL makes a load idempotent in PostgreSQL?

- A) INSERT only
- B) INSERT ... ON CONFLICT DO UPDATE
- C) DELETE then forget to insert
- D) SELECT ... FOR UPDATE

### Q4. What is a watermark in an incremental load?

- A) A logo
- B) A backup
- C) The last loaded point (e.g. max timestamp) to know what is new
- D) A checksum

### Q5. Why compare webhook signatures with `hmac.compare_digest`?

- A) It decodes JSON
- B) It avoids timing attacks
- C) It retries
- D) It is faster

### Q6. A webhook handler should:

- A) Do all heavy work before responding
- B) Never return 2xx
- C) Verify, accept fast (2xx) and process later
- D) Ignore signatures in production

### Q7. Why prefer Parquet over CSV for pipelines?

- A) It is plain text
- B) Excel opens it by default
- C) It has no schema
- D) It stores types and compresses columns

### Q8. You find 45 rows with no quantity. Best action?

- A) Fill them with 1 silently
- B) Guess from price
- C) Delete the file
- D) Keep them as missing, report them, and ask the customer

### Q9. What does `0 2 * * *` mean in cron?

- A) Every Monday
- B) Every day at 02:00
- C) Every 2 minutes
- D) Every 2 hours

### Q10. `pd.to_numeric(s, errors="coerce")` does what with bad values?

- A) Turns them into NaN
- B) Turns them into 0
- C) Raises an error
- D) Deletes the column

## Hands-on practical

### Pipeline command with a run report

Package your week's work as `python -m pipeline run [--full]`. One run: extract CSVs, clean, run quality checks, upsert into Postgres, update the watermark, and print a run summary (rows read, rows loaded, checks failed, duration).

**Steps:**

1. Use logging, not print, for progress.
2. Exit code 1 only on critical check failures.
3. Run it twice and show the summaries.
4. Add 3 unit tests for the quality functions (fake DataFrames).

**Check:**

```bash
python -m pipeline run --full && python -m pipeline run && pytest -q
```

**Pass when:** The first run loads 5000 rows, the second loads 0, the warning about 171 Same Day rows appears both times, and the tests pass.
