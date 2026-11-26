# Week 10 — Docker and containers

**Phase:** Phase 2 — Data and backend integration (weeks 7–12)  
**Dates:** Mon 01 Feb 2027 to Sun 07 Feb 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customers run software on their own servers and clouds. A container packages your app with
everything it needs, so it runs the same way on your laptop and in the customer's environment. Docker and
Docker Compose are standard tools in FDE job posts. This week you containerize the Orders API and run it
with PostgreSQL.

## Learning objectives

At the end of this week, you can:

- Explain images, containers, layers, registries, ports and volumes.
- Run, inspect, log into and stop containers.
- Write a Dockerfile and a `.dockerignore` for a Python API.
- Run a multi-container app (API + PostgreSQL) with Docker Compose.
- Load data into PostgreSQL and connect the API to it with an environment variable.

## Study content

### Images and containers

An **image** is a read-only package: a small Linux file system, your code and its dependencies. A **container** is a
running instance of an image. You can start many containers from one image. Images are built in **layers**;
Docker caches layers, so put the lines that change least (installing packages) before the lines that change most
(copying your code). A **registry** (Docker Hub, GitHub Container Registry, Amazon ECR) stores images.

### Ports, volumes and environment

A container has its own network. `-p 8000:8000` maps a port on your computer to a port in the container.
A container's files disappear when you remove it. A **volume** keeps data outside the container (use it for databases).
Pass settings with **environment variables** (`-e DATABASE_URL=...`), not by editing the image.

### Dockerfile

A **Dockerfile** lists the steps to build an image: `FROM python:3.12-slim`, `WORKDIR /app`,
`COPY requirements.txt .`, `RUN pip install -r requirements.txt`, `COPY app ./app`,
`CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]`.
A `.dockerignore` keeps `.venv`, `.git` and data files out of the image. Run as a non-root user in production.

### Docker Compose

**Compose** describes several services in one `compose.yaml` file: the API, the database, a one-off job.
`docker compose up -d` starts them all. Services find each other by name (`db:5432`). `depends_on` with a
**healthcheck** waits until the database is ready. `docker compose logs -f api` shows logs. `docker compose down -v` removes everything, including volumes.

### PostgreSQL basics

**PostgreSQL** is the most common open-source server database. Connect with `psql` or a connection string:
`postgresql://user:password@host:5432/dbname`. Load CSV with `\copy table FROM 'file.csv' CSV HEADER`.
From Python, use **psycopg** (`pip install "psycopg[binary]"`); parameters use `%s` instead of `?`.

## Diagrams

### From Dockerfile to running container

```mermaid
flowchart LR
  A["Dockerfile + code"] -->|docker build| B["Image (layers)"]
  B -->|docker push| R["Registry"]
  B -->|docker run -p 8000:8000| C["Container"]
  R -->|docker pull| B2["Image on customer server"] --> C2["Container"]
```

### Compose: API + PostgreSQL

```mermaid
flowchart LR
  U["You: curl localhost:8000"] --> API["api container<br/>uvicorn :8000"]
  API -->|"DATABASE_URL=postgresql://app@db:5432/shop"| DB["db container<br/>postgres:16"]
  DB --- V[("volume pgdata")]
  L["loader job (one-off)"] -->|"CSV → tables"| DB
```

## Resources (free, official docs first)

- [Docker: Get started](https://docs.docker.com/get-started/)
- [Docker: Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Docker Compose: Quickstart](https://docs.docker.com/compose/gettingstarted/)
- [Docker Desktop with WSL 2](https://docs.docker.com/desktop/features/wsl/)
- [PostgreSQL official image (Docker Hub)](https://hub.docker.com/_/postgres)
- [psycopg 3 documentation](https://www.psycopg.org/psycopg3/docs/)
- [FastAPI in containers](https://fastapi.tiangolo.com/deployment/docker/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Install Docker and run your first containers | [labs/day-1.md](labs/day-1.md) |
| Tuesday | PostgreSQL in a container with a volume | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Dockerfile for the Orders API | [labs/day-3.md](labs/day-3.md) |
| Thursday | Docker Compose with PostgreSQL | [labs/day-4.md](labs/day-4.md) |
| Friday | API on PostgreSQL | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 10` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
