# Capstone 2 — Brightline Integration Service (end of Phase 2, week 12)

## Problem statement

Brightline's data lives in CSV exports and an order system that sends status webhooks. Support and the future AI copilot
need one clean, trusted, secured source of order data. Build a containerized service that ingests and cleans the data, checks its
quality, loads it idempotently into PostgreSQL, receives signed webhooks, and exposes a secured REST API with a quality report.

## Architecture

```mermaid
flowchart LR
  subgraph Sources["Customer sources"]
    S1["CSV exports (orders, items, customers, products, returns, messy_sales)"]
    S2["Order system webhooks"]
  end
  subgraph Stack["docker compose"]
    P["pipeline job<br/>extract → clean (pandas) → quality checks → upsert"]
    DB[("PostgreSQL 16")]
    API["FastAPI<br/>API key auth · HMAC webhooks"]
  end
  S1 --> P --> DB
  S2 -->|"X-Signature (HMAC-SHA256)"| API --> DB
  P --> Q["quality_report.json"]
  API -->|"/quality/latest"| Q
  C["Clients: support tools, AI copilot (Capstone 3)"] -->|"X-API-Key"| API
```

## Technologies

Python, FastAPI, Pydantic + pydantic-settings, pandas, PostgreSQL, psycopg 3, Docker, Docker Compose, pytest (unit + integration), Make, ruff.

## Requirements (must have)

1. `cp .env.example .env && make up && make load` works from a fresh clone. No other manual steps.
2. The pipeline is **idempotent**: running `make load` twice gives the same row counts (5,000 orders, 1,000 customers, 60 products, 10,124 items, 354 returns).
3. Quality checks: unique keys, allowed statuses, ship_date ≥ order_date, and the Same Day city rule (expected warning: 171 rows). The report is saved and served at `GET /quality/latest`.
4. Endpoints: `GET /health` (checks the DB), `GET /orders/{id}`, `GET /customers/{id}/orders` (filter + pagination), `GET /customers/{id}/health`, `POST /tickets` (validated), `POST /webhooks/order-status` (HMAC, 202 / 401).
5. All data endpoints need `X-API-Key`. Secrets come only from the environment.
6. Tests: ≥ 15 unit tests and ≥ 5 integration tests against PostgreSQL.
7. Docs: README (pitch, quickstart, endpoints, screenshots), `docs/architecture.md`, `docs/runbook.md` (≥ 8 sections), and a demo video of 5 minutes or less.

## Stretch goals

- Incremental loads with a watermark table, plus a `--full` flag.
- Idempotency keys on `POST /tickets`.
- A `pgvector` column ready for Phase 3.
- A GitHub Actions workflow with a Postgres service container for the integration tests.

## Acceptance checklist

- [ ] Fresh clone → `make up && make load` → `curl /health` returns `{"status":"ok","db":"ok"}`.
- [ ] `make load` twice → `SELECT COUNT(*), COUNT(DISTINCT order_id) FROM orders` = `5000 | 5000`.
- [ ] `/orders/42` without a key → 401; with a key → customer 496, total 85.2.
- [ ] Bad webhook signature → 401; good signature → 202.
- [ ] `/quality/latest` shows `same_day_cities` failed rows = 171.
- [ ] `make test && make test-integration` pass.
- [ ] Tag `v2.0`, demo link in README.

## Show it on GitHub and on your resume

- Repo name: `brightline-integration`. First screen: problem → diagram → `make up` quickstart → demo GIF.
- Resume bullet: *"Built a Dockerized integration service (FastAPI, PostgreSQL, pandas) that cleans and idempotently loads 17k customer records, verifies HMAC-signed webhooks, and surfaced a data/policy gap affecting 69% of Same Day orders."*

## Interview questions this prepares you for

1. What does idempotent mean, and how did you make your loader idempotent?
2. How do you verify a webhook? Why use a constant-time comparison?
3. Unit tests vs integration tests: what did each catch in your project?
4. You found that customer data breaks their own policy. How do you raise it, and what do you *not* do?
5. How would you change this design for 100× more data or near-real-time updates?
6. How do you manage secrets across dev, test and prod?
