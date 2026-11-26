# Week 03 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What makes a folder a regular Python package?** → An `__init__.py` file

`__init__.py` marks a regular package (namespace packages exist but are less common).

### Q2 — Answer: C

**What does `@dataclass` generate for you?** → `__init__`, `__repr__` and `__eq__`

Dataclasses auto-generate common methods from the field list.

### Q3 — Answer: A

**Which file name does pytest find automatically?** → test_metrics.py

pytest collects files named `test_*.py` or `*_test.py`.

### Q4 — Answer: D

**What is `tmp_path` in pytest?** → A fixture that gives a temporary folder

It isolates file tests from real data.

### Q5 — Answer: D

**Which log level is for normal progress messages?** → INFO

INFO is for normal events. DEBUG is for detail, WARNING/ERROR for problems.

### Q6 — Answer: A

**Which method is used to read data without changing it?** → GET

GET should be safe and change nothing on the server.

### Q7 — Answer: B

**A call returns `401`. What is the most likely cause?** → Missing or wrong authentication

401 means not authenticated. 403 means authenticated but not allowed.

### Q8 — Answer: D

**Which status codes should a client usually retry?** → 429 and 503

429 and some 5xx codes are temporary. 4xx client errors will fail again.

### Q9 — Answer: C

**Why set `timeout=10` in requests?** → So a slow server cannot block your program forever

Without a timeout, requests can wait indefinitely.

### Q10 — Answer: A

**Where should an API key live?** → In an environment variable or secret manager

Secrets must stay out of code and Git.

## Practical — how to grade it

**Part A:** Expected output: (572, 13), (701, 13), (955, 13). The tie-break by ID is part of the spec. Full marks need a unit test that does not use the real data file.

**Part B:** Grade with these checks: the success test calls `.get` once; the 503 test calls it twice and returns data;
the 400 test raises `requests.HTTPError` after exactly one call. `time.sleep` must be patched (for example
`monkeypatch.setattr(time, "sleep", lambda s: None)`). Full marks when all three pass offline.
