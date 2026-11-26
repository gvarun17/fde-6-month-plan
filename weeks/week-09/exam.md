# Week 09 exam — Build APIs with FastAPI

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 9`

## Multiple-choice questions

### Q1. What creates the `/docs` page in FastAPI?

- A) You write HTML by hand
- B) FastAPI generates it from the OpenAPI schema
- C) Uvicorn
- D) pytest

### Q2. In `/orders/{order_id}`, `order_id` is a:

- A) Query parameter
- B) Path parameter
- C) Body field
- D) Header

### Q3. A client sends `priority: "P9"` but the model allows `^P[123]$`. FastAPI returns:

- A) 404
- B) 500
- C) 422
- D) 200

### Q4. What is a FastAPI dependency?

- A) A pip package
- B) A function FastAPI runs before the endpoint, for shared logic
- C) A test
- D) A database table

### Q5. Which status code fits a successful POST that creates a ticket?

- A) 200
- B) 302
- C) 201
- D) 204

### Q6. Why use `response_model`?

- A) To log requests
- B) To add auth
- C) To speed up SQL
- D) To filter and document the output

### Q7. Where should the API key value come from?

- A) An environment variable or secret manager
- B) The README
- C) Hard-coded in main.py
- D) A query string in shared links

### Q8. `TestClient` lets you:

- A) Generate docs
- B) Run SQL
- C) Call the app in memory in tests without a running server
- D) Deploy to the cloud

### Q9. `limit: int = Query(20, ge=1, le=100)` means:

- A) limit must be between 1 and 100, default 20
- B) limit is ignored
- C) limit is a path parameter
- D) limit is required

### Q10. An order does not exist. The best response is:

- A) 404 Not Found
- B) 200 with an empty body
- C) 500 Internal Server Error
- D) 401

## Hands-on practical

### Account health endpoint

Add `GET /customers/{customer_id}/health` that returns: order count, revenue excluding Cancelled, return count and a health score (reuse your Capstone 1 rules). Protect it with the API key and add 2 tests.

**Steps:**

1. Write the SQL with CTEs.
2. Create a `HealthOut` Pydantic model.
3. Return 404 for unknown customers.
4. Add tests for 572 and for 999999.

**Check:**

```bash
pytest -q && curl -s -H 'X-API-Key: s3cret' localhost:8000/customers/572/health
```

**Pass when:** Customer 572 shows 13 orders and revenue 38510.89; unknown customers return 404; all tests pass.
