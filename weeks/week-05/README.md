# Week 05 — Backend APIs with FastAPI, and Docker

**Phase:** Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)  
**Dates:** Mon 28 Dec 2026 to Sun 03 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

FDEs often build the "glue" service between the product and the customer: an API that exposes
customer data to an AI assistant, or receives events from the customer's systems. FastAPI is the most common
Python framework for this in AI companies. This week you build a tested, documented, secured API on top
of the Brightline database.

Customers run software on their own servers and clouds. A container packages your app with
everything it needs, so it runs the same way on your laptop and in the customer's environment. Docker and
Docker Compose are standard tools in FDE job posts. This week you containerize the Orders API and run it
with PostgreSQL.

## Learning objectives

At the end of this week, you can:

- Create a FastAPI app with path and query parameters and run it locally.
- Validate input and shape output with Pydantic models.
- Return correct status codes (200, 201, 401, 404, 422).
- Protect endpoints with an API-key dependency and add pagination.
- Test the API with FastAPI's TestClient and pytest.
- Explain images, containers, layers, registries, ports and volumes.
- Run, inspect, log into and stop containers.
- Write a Dockerfile and a `.dockerignore` for a Python API.
- Run a multi-container app (API + PostgreSQL) with Docker Compose.
- Load data into PostgreSQL and connect the API to it with an environment variable.

## Study content

### Web frameworks and FastAPI

A **web framework** turns HTTP requests into function calls. In **FastAPI**, a decorator maps a URL to a function:
`@app.get("/orders/{order_id}")`. FastAPI reads the type hints to convert and validate parameters.
It also creates interactive docs at `/docs` (OpenAPI/Swagger) automatically. **Uvicorn** is the server that runs the app.

### Path and query parameters

A **path parameter** is part of the URL: `/orders/42` → `order_id=42`. A **query parameter** comes after `?`:
`/customers/572/orders?status=Delivered&limit=5`. Give query parameters defaults to make them optional.
Use `Query(20, ge=1, le=100)` to set limits. Wrong types return `422` automatically.

### Pydantic models

**Pydantic** models describe data with type hints: `class TicketIn(BaseModel): order_id: int; priority: str`.
FastAPI validates the request body against the model and returns a clear `422` error when it is wrong.
`response_model=OrderOut` filters and documents the output. Use separate models for input (`...In`) and output (`...Out`).

### Dependencies

A **dependency** is a function that FastAPI runs before your endpoint. Use dependencies for shared work:
open a database connection (`Depends(get_db)`), check an API key, read the current user.
A dependency can raise `HTTPException(401)` to stop the request. This keeps security in one place.

### Testing APIs

`TestClient(app)` calls your app in memory, with no real server. `client.get("/health").json()` returns the body.
Test the happy path and the error paths: missing key (401), unknown ID (404), bad input (422).
Use a small test database or the read-only course database, never the customer's production data.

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

### Request flow inside FastAPI

```mermaid
sequenceDiagram
  participant C as Client
  participant U as Uvicorn
  participant F as FastAPI router
  participant D as Dependencies
  participant E as Endpoint
  participant DB as SQLite
  C->>U: GET /orders/42 (X-API-Key)
  U->>F: ASGI request
  F->>D: require_key(), get_db()
  D-->>F: ok, connection
  F->>E: get_order(order_id=42, db)
  E->>DB: SELECT ... WHERE order_id = ?
  DB-->>E: row
  E-->>C: 200 JSON (validated by OrderOut)
```

### Orders API endpoints

```mermaid
flowchart LR
  A["GET /health"] --> X["no auth"]
  B["GET /orders/{id}"] --> K["API key"]
  C["GET /customers/{id}/orders?status&limit&offset"] --> K
  D["POST /tickets (TicketIn)"] --> K
  K --> DB[("shop.db")]
```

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

- [FastAPI tutorial: First steps](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI: Path and query parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
- [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [FastAPI: Testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [Pydantic documentation](https://docs.pydantic.dev/latest/)
- [Reference solution in this repo](../../solutions/week-09-orders-api/) — use only when stuck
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
| Monday | Hello FastAPI · Endpoints over the database | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Pydantic models and status codes · API-key security | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Test the API · Install Docker and run your first containers | [labs/day-3.md](labs/day-3.md) |
| Thursday | PostgreSQL in a container with a volume · Dockerfile for the Orders API | [labs/day-4.md](labs/day-4.md) |
| Friday | Docker Compose with PostgreSQL · API on PostgreSQL | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 5` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Intensive week.** This week holds two weeks of the original plan. Each day has a Part A and a Part B (about 5 hours together). Use Sunday for overflow, and skip the optional reading in the resources if you run late.
