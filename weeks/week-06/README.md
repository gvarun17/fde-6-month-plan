# Week 06 — Data integration pipelines and Capstone 2

**Phase:** Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)  
**Dates:** Mon 04 Jan 2027 to Sun 10 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

The hardest part of most customer deployments is the data. Customer data is late, messy and in many
formats. An FDE builds pipelines that load it safely, checks its quality, and reacts to events from customer
systems. This week you use pandas for cleaning, write data-quality checks, make loads idempotent, and
receive signed webhooks.

This week you combine Phase 1 into one service that you could hand to a customer: ingestion,
a database, a secured API, quality reports and a runbook. You also practise how FDEs deliver: configuration
by environment, clear docs, and a short demo. See `capstones/capstone-2/README.md` for the full brief.

## Learning objectives

At the end of this week, you can:

- Explain ETL vs ELT, batch vs event-driven, and full vs incremental loads.
- Load, clean, join and aggregate data with pandas, and write Parquet files.
- Write automated data-quality checks and a quality report.
- Make a load idempotent with upserts (INSERT ... ON CONFLICT).
- Receive and verify a signed webhook, and schedule a job with cron.
- Structure a service with settings from the environment (12-factor style).
- Combine pipeline, database and API into one Compose stack.
- Write integration tests that run against a real database in a container.
- Write a runbook and an architecture diagram for the customer.
- Record a 5-minute demo that explains value, not only code.

## Study content

### Pipelines

A **data pipeline** moves data from a **source** to a **target** in steps. **ETL** = extract, transform, load (clean before
loading). **ELT** = extract, load, transform inside the database (common in cloud warehouses). **Batch** pipelines run on
a schedule (every night). **Event-driven** pipelines react to events (a webhook says an order changed). A **full load**
reloads everything. An **incremental load** loads only new or changed rows since the last run (the **watermark**).

### pandas

**pandas** works with tables in memory, called **DataFrames**. `pd.read_csv()` loads data. `df.head()`, `df.info()`
and `df.describe()` explore it. `df.merge()` joins. `df.groupby("region")["revenue"].sum()` aggregates.
`df.drop_duplicates()`, `.str.strip()`, `pd.to_datetime(..., format="mixed")` and `pd.to_numeric(..., errors="coerce")`
clean. **Parquet** is a compressed, typed, column file format; it is faster and safer than CSV for pipelines.

### Data quality

Check data before you trust it. Common checks: required columns exist, keys are unique and not null, values are in an
allowed set (status in Delivered/Shipped/Cancelled), dates are logical (ship_date ≥ order_date), row counts are in an
expected range, and business rules hold (Same Day only in allowed cities). A failed check must be visible: log it,
write a report, and alert someone. Never fix a customer's data silently.

### Idempotency and upserts

An operation is **idempotent** when running it twice gives the same result as running it once. Pipelines are retried,
so loads must be idempotent. In PostgreSQL, an **upsert** inserts a row or updates it if the key already exists:
`INSERT ... ON CONFLICT (order_id) DO UPDATE SET status = EXCLUDED.status`. SQLite supports the same syntax.

### Webhooks and scheduling

A **webhook** is an HTTP POST that another system sends to your API when something happens. Anyone can call your URL,
so verify the sender: the sender signs the body with a shared secret using **HMAC-SHA256** and puts the signature in a
header. You compute the same signature and compare with `hmac.compare_digest`. Return `2xx` fast and do heavy work later.
**cron** runs a command on a schedule: `0 2 * * *` = every day at 02:00.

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

### Brightline integration pipeline

```mermaid
flowchart LR
  S1["CSV export (messy_sales.csv)"] --> E["Extract"]
  S2["Orders DB"] --> E
  E --> T["Transform (pandas): clean, dedupe, type"]
  T --> Q{"Quality checks pass?"}
  Q -- no --> R["quality_report.json + alert"]
  Q -- yes --> L["Load: upsert into Postgres"]
  L --> W["watermark = max(order_date)"]
  WH["Webhook: order.status_changed"] -->|HMAC verified| L
```

### Webhook signature check

```mermaid
sequenceDiagram
  participant S as Customer system
  participant A as Your API
  S->>S: sig = HMAC_SHA256(secret, body)
  S->>A: POST /webhooks/order-status + X-Signature: sig
  A->>A: expected = HMAC_SHA256(secret, raw body)
  alt compare_digest(sig, expected)
    A-->>S: 202 Accepted (queue the update)
  else mismatch
    A-->>S: 401 Unauthorized
  end
```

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
  API --> U["Support tools / AI assistant (Phase 2)"]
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

- [pandas: 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [pandas: Working with text data](https://pandas.pydata.org/docs/user_guide/text.html)
- [PostgreSQL: INSERT ... ON CONFLICT](https://www.postgresql.org/docs/current/sql-insert.html)
- [Python docs: hmac](https://docs.python.org/3/library/hmac.html)
- [GitHub Docs: Validating webhook deliveries (example of HMAC)](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [crontab.guru (cron expression helper)](https://crontab.guru/)
- [Reference solution: cleaning script](../../solutions/week-11-pipeline/) — use only when stuck
- [The Twelve-Factor App](https://12factor.net/)
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Testcontainers for Python](https://testcontainers-python.readthedocs.io/)
- [GNU Make manual (intro)](https://www.gnu.org/software/make/manual/make.html#Introduction)
- [Google SRE book: Being on-call (runbook mindset)](https://sre.google/sre-book/being-on-call/)
- [OBS Studio (free screen recording)](https://obsproject.com/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | pandas basics on customer data · Clean messy data to Parquet | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Data-quality checks · Idempotent incremental load | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Signed webhook and a scheduled job · Settings, structure and Makefile | [labs/day-3.md](labs/day-3.md) |
| Thursday | One stack: pipeline, database, API · Integration tests | [labs/day-4.md](labs/day-4.md) |
| Friday | Runbook and architecture docs · Demo and publish | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 6` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Intensive week.** This week holds two weeks of the original plan. Each day has a Part A and a Part B (about 5 hours together). Use Sunday for overflow, and skip the optional reading in the resources if you run late.
