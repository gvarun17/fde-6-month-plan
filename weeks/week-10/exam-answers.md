# Week 10 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: A

**What is the difference between an image and a container?** → An image is a package; a container is a running instance of it

You start containers from images.

### Q2 — Answer: A

**What does `-p 8000:8000` do?** → Maps host port 8000 to container port 8000

It publishes a container port on the host.

### Q3 — Answer: B

**Why use a volume for PostgreSQL?** → The data survives when the container is removed

Container file systems are temporary.

### Q4 — Answer: A

**Why copy requirements.txt and install before copying the code?** → Layer caching: code changes do not reinstall packages

Stable layers first speeds up rebuilds.

### Q5 — Answer: C

**In Compose, how does the API reach the database?** → By the service name, e.g. db:5432

Compose creates a network where service names resolve.

### Q6 — Answer: A

**What does `depends_on` with `condition: service_healthy` do?** → Waits until the db healthcheck passes before starting the dependent service

It avoids connection errors at startup.

### Q7 — Answer: A

**What should `.dockerignore` contain?** → .venv, .git and local data files

Keep the build context small and free of secrets.

### Q8 — Answer: C

**psycopg query parameters use:** → %s

psycopg uses %s (or %(name)s) placeholders.

### Q9 — Answer: D

**`docker compose down -v` also:** → Removes named volumes (deletes database data)

Be careful: -v deletes data.

### Q10 — Answer: D

**Why run the container as a non-root user?** → Less damage if the app is compromised

Least privilege reduces risk.

## Practical — how to grade it

Pass when: no manual steps besides the one command (and having the course data folder), the loader is idempotent (running `up` twice does not fail or duplicate rows), and the README has a Quickstart. Clean up with `docker compose down -v` and `rm -rf /tmp/fresh`.
