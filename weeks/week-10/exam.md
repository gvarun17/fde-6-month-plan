# Week 10 exam — Docker and containers

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 10`

## Multiple-choice questions

### Q1. What is the difference between an image and a container?

- A) An image is a package; a container is a running instance of it
- B) A container is stored in a registry
- C) Images run, containers are files
- D) No difference

### Q2. What does `-p 8000:8000` do?

- A) Maps host port 8000 to container port 8000
- B) Sets the password
- C) Sets the CPU count
- D) Names the container

### Q3. Why use a volume for PostgreSQL?

- A) Faster CPU
- B) The data survives when the container is removed
- C) It is required for networking
- D) It encrypts data

### Q4. Why copy requirements.txt and install before copying the code?

- A) Layer caching: code changes do not reinstall packages
- B) It makes the image smaller
- C) Docker requires it
- D) To run tests

### Q5. In Compose, how does the API reach the database?

- A) localhost:5432
- B) Through the internet
- C) By the service name, e.g. db:5432
- D) It cannot

### Q6. What does `depends_on` with `condition: service_healthy` do?

- A) Waits until the db healthcheck passes before starting the dependent service
- B) Deletes volumes
- C) Starts services in random order
- D) Restarts the db

### Q7. What should `.dockerignore` contain?

- A) .venv, .git and local data files
- B) app/
- C) The Dockerfile
- D) requirements.txt

### Q8. psycopg query parameters use:

- A) :name only
- B) ?
- C) %s
- D) {x}

### Q9. `docker compose down -v` also:

- A) Builds images
- B) Starts services
- C) Pushes images
- D) Removes named volumes (deletes database data)

### Q10. Why run the container as a non-root user?

- A) Smaller image
- B) Faster startup
- C) Required by Python
- D) Less damage if the app is compromised

## Hands-on practical

### One-command environment

Make your `orders-api` repository start completely with one command from a fresh clone: `docker compose up -d --build`. The loader must run once and the API must answer.

**Steps:**

1. Delete your local stack: `docker compose down -v`.
2. Clone your repo into `/tmp/fresh` and run the command there.
3. Wait for the loader to finish. Call `/health` and `/orders/42`.
4. Document the command in the README.

**Check:**

```bash
cd /tmp/fresh/orders-api && docker compose up -d --build && sleep 20 && curl -s localhost:8000/health
```

**Pass when:** A fresh clone starts with one command, `/health` returns db ok, and the README explains it.
