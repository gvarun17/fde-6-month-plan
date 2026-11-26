# Week 03 exam — Python packages and tests, HTTP APIs, and Capstone 1

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 3`

## Multiple-choice questions

### Q1. What makes a folder a regular Python package?

- A) A `main.py` file
- B) An `__init__.py` file
- C) A `.venv` folder
- D) A README

### Q2. What does `@dataclass` generate for you?

- A) Unit tests
- B) A database table
- C) `__init__`, `__repr__` and `__eq__`
- D) A CLI

### Q3. Which file name does pytest find automatically?

- A) test_metrics.py
- B) metrics_check.py
- C) check.py
- D) tests.txt

### Q4. What is `tmp_path` in pytest?

- A) A config file
- B) An environment variable
- C) A slow test
- D) A fixture that gives a temporary folder

### Q5. Which log level is for normal progress messages?

- A) DEBUG
- B) CRITICAL
- C) ERROR
- D) INFO

### Q6. Which method is used to read data without changing it?

- A) GET
- B) POST
- C) DELETE
- D) PATCH

### Q7. A call returns `401`. What is the most likely cause?

- A) The server crashed
- B) Missing or wrong authentication
- C) The resource moved
- D) Too many requests

### Q8. Which status codes should a client usually retry?

- A) 401 and 403
- B) 200 and 201
- C) 400 and 404
- D) 429 and 503

### Q9. Why set `timeout=10` in requests?

- A) It is required by HTTP
- B) To retry
- C) So a slow server cannot block your program forever
- D) To make calls faster

### Q10. Where should an API key live?

- A) In an environment variable or secret manager
- B) In a public README
- C) In the URL of a shared link
- D) In the code

## Hands-on practical

### Top customers feature with tests + Resilient rate client

**Part A — Top customers feature with tests:** Add `top_customers(orders, n)` to `metrics.py`. It returns the `n` customer IDs with the most orders, as a list of `(customer_id, count)` tuples, sorted by count (high to low) and then by ID (low to high). Add a CLI option `--top N`.

**Part B — Resilient rate client:** Write `fetch_rate(currency, session)` that calls the FX API through `get_json`, and three offline tests: success, a 503 then success (retry works), and a 400 (no retry, error raised).

**Steps:**

1. (A) Write the test first with a fake list of 6 orders.
2. (A) Implement the function with `collections.Counter`.
3. (A) Add `--top` to the CLI.
4. (A) Run ruff and pytest. Commit and push.
5. (B) Use a fake session object whose `.get()` returns prepared fake responses.
6. (B) Patch `time.sleep` so tests do not wait.
7. (B) Assert how many times `.get()` was called.

**Check:**

```bash
# Part A
python -m brightline.cli --top 3
pytest -q
# Part B
pytest -q tests/test_http.py
```

**Pass when:** Part A: `--top 3` prints customers 572, 701 and 955 with 13 orders each, and all tests pass. Part B: 3 tests pass in under 2 seconds with the network turned off.
