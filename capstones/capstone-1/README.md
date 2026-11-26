# Capstone 1 — Account Health Report CLI (end of Phase 1, week 6)

## Problem statement

Brightline's account managers do not know which customers are at risk. They export CSV files and read them by hand.
Build a command-line tool that reads Brightline's order data, scores each account's health with documented rules,
converts revenue to another currency with a live FX API, and writes a Markdown report that a manager can read in 2 minutes.

## Architecture

```mermaid
flowchart LR
  subgraph Input
    A["orders.csv"]
    B["order_items.csv"]
    C["products.csv / customers.csv / returns.csv"]
  end
  A & B & C --> D["brightline.data<br/>(dataclasses)"]
  D --> E["brightline.metrics<br/>account_health(), health_score(), top_customers()"]
  F["Frankfurter FX API"] -->|"requests + timeout + retry"| G["brightline.fx<br/>usd_to(), cache"]
  E --> H["brightline.report<br/>Markdown"]
  G --> H
  H --> I["reports/account-health.md"]
  J["brightline.cli (argparse + logging)"] --> E
  J --> H
```

## Technologies

Python 3.12, standard library (`csv`, `dataclasses`, `argparse`, `logging`), `requests`, `pytest`, `ruff`, Git and GitHub.

## Requirements (must have)

1. `python -m brightline.cli --account <id>` prints: order count, revenue excluding Cancelled (USD and one other currency), last order date, returns and cancellations, and a health score with its reasons.
2. `--report <path>` writes a Markdown report: title, date, a table of the top 10 accounts by revenue with scores, and a "Risks" section (for example, accounts with 0 orders in the last 180 days of the data).
3. Scoring rules are documented in the README and in a docstring.
4. The FX call has a timeout and retries on 429/5xx, and the tool still works (in USD only, with a warning) if the API is down.
5. At least 10 unit tests. They run **offline** (the FX API is mocked) and do not read the real data folder.
6. `ruff check .` is clean. The README has install, usage, an example output, design choices and limits.

## Stretch goals

- `--format json` for machine-readable output.
- Package with `pyproject.toml` so `pip install .` gives a `brightline` command.
- A GitHub Actions workflow that runs ruff and pytest (week 21 shows how).

## Acceptance checklist

- [ ] `python -m brightline.cli --account 572` shows 13 orders and revenue 38,510.89 USD (excluding Cancelled).
- [ ] `python -m brightline.cli --top 3` → 572, 701, 955 (13 orders each).
- [ ] Report file exists and renders on GitHub.
- [ ] `pytest -q` passes with the network off.
- [ ] Tag `v1.0` exists.

## Show it on GitHub and on your resume

- Repo name: `brightline-tools`. Pin it. First screen: one-line pitch, the diagram, an example report screenshot.
- Resume bullet: *"Built a tested Python CLI that scores 1,000 customer accounts from CSV exports and a live FX API (timeouts, retries, offline-mocked tests); generates manager-ready Markdown reports."*

## Interview questions this prepares you for

1. How do you design an API client that does not hang or crash when the API is slow or down?
2. Why mock network calls in unit tests? What can mocks hide?
3. How did you choose your health-score rules, and how would you validate them with the customer?
4. Why dataclasses instead of dicts? When would you use dicts?
5. How would you handle a CSV export that grows to 50 million rows?
