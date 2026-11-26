# Week 06 exam — HTTP, REST APIs and Capstone 1

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 6`

## Multiple-choice questions

### Q1. Which method is used to read data without changing it?

- A) PATCH
- B) POST
- C) DELETE
- D) GET

### Q2. A call returns `401`. What is the most likely cause?

- A) Too many requests
- B) Missing or wrong authentication
- C) The server crashed
- D) The resource moved

### Q3. Which status codes should a client usually retry?

- A) 400 and 404
- B) 200 and 201
- C) 401 and 403
- D) 429 and 503

### Q4. Why set `timeout=10` in requests?

- A) It is required by HTTP
- B) So a slow server cannot block your program forever
- C) To retry
- D) To make calls faster

### Q5. Where should an API key live?

- A) In the code
- B) In the URL of a shared link
- C) In an environment variable or secret manager
- D) In a public README

### Q6. What does pagination solve?

- A) Encryption
- B) Authentication
- C) Large result sets split into pages
- D) Slow DNS

### Q7. What does `r.raise_for_status()` do?

- A) Raises an HTTPError for 4xx/5xx codes
- B) Prints the status
- C) Converts to JSON
- D) Retries the call

### Q8. What is exponential backoff?

- A) Using HTTP/2
- B) Waiting longer after each failed attempt (1s, 2s, 4s...)
- C) Compressing data
- D) Sending requests in parallel

### Q9. Why mock an API in unit tests?

- A) To hide bugs
- B) To save disk space
- C) To test faster and without the network
- D) Because APIs are illegal in tests

### Q10. Which header usually carries a bearer token?

- A) Content-Type
- B) Accept
- C) Authorization
- D) User-Agent

## Hands-on practical

### Resilient rate client

Write `fetch_rate(currency, session)` that calls the FX API through `get_json`, and three offline tests: success, a 503 then success (retry works), and a 400 (no retry, error raised).

**Steps:**

1. Use a fake session object whose `.get()` returns prepared fake responses.
2. Patch `time.sleep` so tests do not wait.
3. Assert how many times `.get()` was called.

**Check:**

```bash
pytest -q tests/test_http.py
```

**Pass when:** 3 tests pass in under 2 seconds with the network turned off.
