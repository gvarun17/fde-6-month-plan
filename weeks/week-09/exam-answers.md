# Week 09 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What creates the `/docs` page in FastAPI?** → FastAPI generates it from the OpenAPI schema

FastAPI builds an OpenAPI schema from your routes and models.

### Q2 — Answer: B

**In `/orders/{order_id}`, `order_id` is a:** → Path parameter

It is part of the URL path.

### Q3 — Answer: C

**A client sends `priority: "P9"` but the model allows `^P[123]$`. FastAPI returns:** → 422

Validation errors return 422 Unprocessable Entity.

### Q4 — Answer: B

**What is a FastAPI dependency?** → A function FastAPI runs before the endpoint, for shared logic

Dependencies handle DB sessions, auth and more.

### Q5 — Answer: C

**Which status code fits a successful POST that creates a ticket?** → 201

201 Created.

### Q6 — Answer: D

**Why use `response_model`?** → To filter and document the output

It validates and limits what the API returns.

### Q7 — Answer: A

**Where should the API key value come from?** → An environment variable or secret manager

Keep secrets out of code.

### Q8 — Answer: C

**`TestClient` lets you:** → Call the app in memory in tests without a running server

It uses the ASGI app directly.

### Q9 — Answer: A

**`limit: int = Query(20, ge=1, le=100)` means:** → limit must be between 1 and 100, default 20

`ge` and `le` set bounds.

### Q10 — Answer: A

**An order does not exist. The best response is:** → 404 Not Found

404 tells the client the resource is missing.

## Practical — how to grade it

Check: 13 orders, revenue 38510.89 (excluding Cancelled), correct 404, API key required, at least 2 new tests. The score value depends on the learner's documented rules.
