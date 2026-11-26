# Week 06 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: D

**Which method is used to read data without changing it?** → GET

GET should be safe and change nothing on the server.

### Q2 — Answer: B

**A call returns `401`. What is the most likely cause?** → Missing or wrong authentication

401 means not authenticated. 403 means authenticated but not allowed.

### Q3 — Answer: D

**Which status codes should a client usually retry?** → 429 and 503

429 and some 5xx codes are temporary. 4xx client errors will fail again.

### Q4 — Answer: B

**Why set `timeout=10` in requests?** → So a slow server cannot block your program forever

Without a timeout, requests can wait indefinitely.

### Q5 — Answer: C

**Where should an API key live?** → In an environment variable or secret manager

Secrets must stay out of code and Git.

### Q6 — Answer: C

**What does pagination solve?** → Large result sets split into pages

The client requests page after page.

### Q7 — Answer: A

**What does `r.raise_for_status()` do?** → Raises an HTTPError for 4xx/5xx codes

It turns an error status into an exception.

### Q8 — Answer: B

**What is exponential backoff?** → Waiting longer after each failed attempt (1s, 2s, 4s...)

It reduces load on a struggling server.

### Q9 — Answer: C

**Why mock an API in unit tests?** → To test faster and without the network

Mocked tests are fast, stable and repeatable.

### Q10 — Answer: C

**Which header usually carries a bearer token?** → Authorization

`Authorization: Bearer <token>`.

## Practical — how to grade it

Grade with these checks: the success test calls `.get` once; the 503 test calls it twice and returns data;
the 400 test raises `requests.HTTPError` after exactly one call. `time.sleep` must be patched (for example
`monkeypatch.setattr(time, "sleep", lambda s: None)`). Full marks when all three pass offline.
