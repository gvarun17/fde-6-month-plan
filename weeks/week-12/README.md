# Week 12 — Capstone 2: the Brightline Integration Service

**Phase:** Phase 2 — Data and backend integration (weeks 7–12)  
**Dates:** Mon 15 Feb 2027 to Sun 21 Feb 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

This week you combine Phase 2 into one service that you could hand to a customer: ingestion,
a database, a secured API, quality reports and a runbook. You also practise how FDEs deliver: configuration
by environment, clear docs, and a short demo. See `capstones/capstone-2/README.md` for the full brief.

## Learning objectives

At the end of this week, you can:

- Structure a service with settings from the environment (12-factor style).
- Combine pipeline, database and API into one Compose stack.
- Write integration tests that run against a real database in a container.
- Write a runbook and an architecture diagram for the customer.
- Record a 5-minute demo that explains value, not only code.

## Study content

### Twelve-factor configuration

Keep **config in the environment**, not in code: database URL, API keys, feature flags. One image runs in dev, test and
production with different variables. Use **pydantic-settings** to read and validate env vars into a typed `Settings` object.
For local work, put values in a `.env` file and add `.env` to `.gitignore`. Commit a `.env.example` with fake values.

### Project structure for a service

A clear layout helps the next engineer: `app/` (API), `pipeline/` (jobs), `tests/unit`, `tests/integration`,
`compose.yaml`, `Dockerfile`, `Makefile` (short commands: `make up`, `make test`, `make load`), `docs/` (runbook,
architecture), and `README.md`. One command for each common task.

### Integration tests

**Unit tests** check one function with fakes. **Integration tests** check that parts work together: the API with a real
PostgreSQL. Start a throwaway database (Compose service or Testcontainers), load a small fixture data set, run the tests,
then remove it. Keep integration tests fewer and slower; keep unit tests many and fast.

### Runbooks

A **runbook** tells an on-call engineer what to do: how to start, stop and check the service; where logs are; what each
alert means; how to re-run a failed load; how to rotate the API key; who to contact. Write it for someone tired at 3 AM.
Customers trust FDEs who leave good runbooks.

### Demos that sell outcomes

An FDE demo starts with the **customer's problem** and the **result** ("Support can now see account health in one call"),
then shows the system working on their data, then explains limits and next steps. Keep it short (5 minutes), rehearse it,
and have a backup recording. Show the quality report: it proves that you care about their data.

## Diagrams

### Capstone 2 architecture

```mermaid
flowchart LR
  subgraph Customer data
    C1["CSV exports"]
    C2["Order-status webhooks"]
  end
  subgraph Stack["docker compose"]
    J["pipeline job<br/>clean + checks + upsert"]
    DB[("PostgreSQL")]
    API["FastAPI<br/>API key auth"]
  end
  C1 --> J --> DB
  C2 -->|HMAC| API --> DB
  API --> U["Support tools / AI assistant (Phase 3)"]
  J --> QR["quality_report.json"]
```

### Delivery checklist flow

```mermaid
flowchart TD
  A["Code complete"] --> B["Unit + integration tests green"]
  B --> C["make up from fresh clone"]
  C --> D["Runbook + architecture docs"]
  D --> E["Demo script + recording"]
  E --> F["Tag v2.0 and publish"]
```

## Resources (free, official docs first)

- [The Twelve-Factor App](https://12factor.net/)
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Testcontainers for Python](https://testcontainers-python.readthedocs.io/)
- [GNU Make manual (intro)](https://www.gnu.org/software/make/manual/make.html#Introduction)
- [Google SRE book: Being on-call (runbook mindset)](https://sre.google/sre-book/being-on-call/)
- [OBS Studio (free screen recording)](https://obsproject.com/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Settings, structure and Makefile | [labs/day-1.md](labs/day-1.md) |
| Tuesday | One stack: pipeline, database, API | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Integration tests | [labs/day-3.md](labs/day-3.md) |
| Thursday | Runbook and architecture docs | [labs/day-4.md](labs/day-4.md) |
| Friday | Demo and publish | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 12` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
