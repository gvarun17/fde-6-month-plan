# Week 05 exam — Backend APIs with FastAPI, and Docker

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 5`

## Multiple-choice questions

### Q1. What creates the `/docs` page in FastAPI?

- A) You write HTML by hand
- B) FastAPI generates it from the OpenAPI schema
- C) pytest
- D) Uvicorn

### Q2. In `/orders/{order_id}`, `order_id` is a:

- A) Body field
- B) Path parameter
- C) Query parameter
- D) Header

### Q3. A client sends `priority: "P9"` but the model allows `^P[123]$`. FastAPI returns:

- A) 422
- B) 500
- C) 200
- D) 404

### Q4. What is a FastAPI dependency?

- A) A pip package
- B) A function FastAPI runs before the endpoint, for shared logic
- C) A database table
- D) A test

### Q5. Which status code fits a successful POST that creates a ticket?

- A) 200
- B) 204
- C) 302
- D) 201

### Q6. What is the difference between an image and a container?

- A) No difference
- B) A container is stored in a registry
- C) An image is a package; a container is a running instance of it
- D) Images run, containers are files

### Q7. What does `-p 8000:8000` do?

- A) Maps host port 8000 to container port 8000
- B) Sets the CPU count
- C) Sets the password
- D) Names the container

### Q8. Why use a volume for PostgreSQL?

- A) It is required for networking
- B) Faster CPU
- C) The data survives when the container is removed
- D) It encrypts data

### Q9. Why copy requirements.txt and install before copying the code?

- A) Layer caching: code changes do not reinstall packages
- B) It makes the image smaller
- C) Docker requires it
- D) To run tests

### Q10. In Compose, how does the API reach the database?

- A) localhost:5432
- B) It cannot
- C) By the service name, e.g. db:5432
- D) Through the internet

## Hands-on practical

### Account health endpoint + One-command environment

**Part A — Account health endpoint:** Add `GET /customers/{customer_id}/health` that returns: order count, revenue excluding Cancelled, return count and a health score (reuse your Capstone 1 rules). Protect it with the API key and add 2 tests.

**Part B — One-command environment:** Make your `orders-api` repository start completely with one command from a fresh clone: `docker compose up -d --build`. The loader must run once and the API must answer.

**Steps:**

1. (A) Write the SQL with CTEs.
2. (A) Create a `HealthOut` Pydantic model.
3. (A) Return 404 for unknown customers.
4. (A) Add tests for 572 and for 999999.
5. (B) Delete your local stack: `docker compose down -v`.
6. (B) Clone your repo into `/tmp/fresh` and run the command there.
7. (B) Wait for the loader to finish. Call `/health` and `/orders/42`.
8. (B) Document the command in the README.

**Check:**

```bash
# Part A
pytest -q && curl -s -H 'X-API-Key: s3cret' localhost:8000/customers/572/health
# Part B
cd /tmp/fresh/orders-api && docker compose up -d --build && sleep 20 && curl -s localhost:8000/health
```

**Pass when:** Part A: Customer 572 shows 13 orders and revenue 38510.89; unknown customers return 404; all tests pass. Part B: A fresh clone starts with one command, `/health` returns db ok, and the README explains it.
