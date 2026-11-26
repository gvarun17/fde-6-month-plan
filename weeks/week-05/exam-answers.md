# Week 05 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What creates the `/docs` page in FastAPI?** → FastAPI generates it from the OpenAPI schema

FastAPI builds an OpenAPI schema from your routes and models.

### Q2 — Answer: B

**In `/orders/{order_id}`, `order_id` is a:** → Path parameter

It is part of the URL path.

### Q3 — Answer: A

**A client sends `priority: "P9"` but the model allows `^P[123]$`. FastAPI returns:** → 422

Validation errors return 422 Unprocessable Entity.

### Q4 — Answer: B

**What is a FastAPI dependency?** → A function FastAPI runs before the endpoint, for shared logic

Dependencies handle DB sessions, auth and more.

### Q5 — Answer: D

**Which status code fits a successful POST that creates a ticket?** → 201

201 Created.

### Q6 — Answer: C

**What is the difference between an image and a container?** → An image is a package; a container is a running instance of it

You start containers from images.

### Q7 — Answer: A

**What does `-p 8000:8000` do?** → Maps host port 8000 to container port 8000

It publishes a container port on the host.

### Q8 — Answer: C

**Why use a volume for PostgreSQL?** → The data survives when the container is removed

Container file systems are temporary.

### Q9 — Answer: A

**Why copy requirements.txt and install before copying the code?** → Layer caching: code changes do not reinstall packages

Stable layers first speeds up rebuilds.

### Q10 — Answer: C

**In Compose, how does the API reach the database?** → By the service name, e.g. db:5432

Compose creates a network where service names resolve.

## Practical — how to grade it

**Part A:** Check: 13 orders, revenue 38510.89 (excluding Cancelled), correct 404, API key required, at least 2 new tests. The score value depends on the learner's documented rules.

**Part B:** Pass when: no manual steps besides the one command (and having the course data folder), the loader is idempotent (running `up` twice does not fail or duplicate rows), and the README has a Quickstart. Clean up with `docker compose down -v` and `rm -rf /tmp/fresh`.
