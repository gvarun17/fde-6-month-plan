# Week 03 — Python packages and tests, HTTP APIs, and Capstone 1

**Phase:** Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)  
**Dates:** Mon 14 Dec 2026 to Sun 20 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

At a customer site you deliver tools that other people run and maintain. They must be organized,
tested and easy to use. This week you turn scripts into a small package with classes, automated tests,
a command-line interface and logging. Interviewers for FDE roles check that you write clean, tested,
production-style code, not only scripts that work once.

Most FDE work is integration: you connect the product to the customer's systems through APIs.
You must understand HTTP, read API documentation, authenticate, handle errors, rate limits and pagination,
and write a client that does not break when the network is slow. This week ends with Capstone 1:
an account-health report tool that combines customer data with a live API.

## Learning objectives

At the end of this week, you can:

- Organize code into modules and a package and run it with `python -m`.
- Model data with classes and `@dataclass`, and add type hints.
- Write and run unit tests with pytest, including fixtures and `tmp_path`.
- Build a command-line tool with argparse and use the logging module.
- Debug with breakpoints in VS Code and lint code with ruff.
- Explain HTTP requests and responses: method, URL, headers, body and status code.
- Call REST APIs with curl and with Python `requests`.
- Use query parameters, pagination and authentication headers.
- Add timeouts, retries with backoff, and clear error handling to an API client.
- Mock an API in tests so tests run without the network.
- Ship Capstone 1: a tested CLI that produces a Markdown report.

## Study content

### Modules and packages

A **module** is one `.py` file. A **package** is a folder of modules with an `__init__.py` file.
`from brightline.metrics import revenue_by_category` imports one function. Run a module of a package with
`python -m brightline.cli`. A clear layout: `brightline/` (code), `tests/` (tests), `pyproject.toml` (project info).

### Classes and dataclasses

A **class** groups data and the functions that work on that data (methods). An **object** is one instance.
`@dataclass` writes the boring parts for you (`__init__`, `__repr__`, `==`).
Example: `@dataclass class Order: order_id: int; status: str; ship_mode: str`.
Use classes when data has clear fields and rules. Use plain functions for simple steps.

### Type hints

**Type hints** say what types a function expects and returns: `def total(items: list[float]) -> float:`.
Python does not enforce them at run time, but editors and tools (mypy, pyright) use them to find bugs early.
They also document your code for the next engineer.

### Testing with pytest

A **unit test** checks one small piece of code. With **pytest**, write functions named `test_...` in files
named `test_*.py`, and use plain `assert`. Run `pytest -q`. A **fixture** gives test data to many tests.
`tmp_path` is a built-in fixture with a temporary folder, so tests never touch real customer files.
Write a test for each bug that you fix, so the bug cannot come back.

### CLI tools and logging

**argparse** reads command-line options: `--status Cancelled`, `--limit 5`. It creates `--help` for free.
**logging** is better than `print` for tools: it has levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`) and can write
to files. Print the result for the user. Log what the program does for the engineer.

### Debugging and linting

A **breakpoint** stops the program on a line so you can see the values of variables. In VS Code, click left of the
line number, then press F5. In the terminal, put `breakpoint()` in the code. A **linter** such as **ruff** finds
unused imports, bad names and simple bugs. `ruff format` makes the code style consistent.

### HTTP in one page

A client sends a **request**. A server sends back a **response**. A request has a **method** (`GET` reads,
`POST` creates, `PUT`/`PATCH` changes, `DELETE` removes), a **URL**, **headers** (extra information such as
`Authorization` and `Content-Type`) and sometimes a **body** (often JSON). A response has a **status code**,
headers and a body. HTTPS is HTTP with encryption (TLS).

### Status codes

`2xx` means success (`200 OK`, `201 Created`, `204 No Content`). `3xx` means redirect.
`4xx` means the client made a mistake: `400` bad request, `401` not authenticated, `403` not allowed,
`404` not found, `422` validation error, `429` too many requests. `5xx` means the server failed (`500`, `502`, `503`).
Retry only on `429` and some `5xx` codes, never on `400` or `401`.

### REST and JSON APIs

A **REST API** uses URLs for resources (`/orders/42`) and HTTP methods for actions.
**Query parameters** filter or page results: `?per_page=5&page=2`. **Pagination** splits large results into pages;
the API tells you the next page in the body or in a `Link` header. **Rate limits** cap how many calls you can make;
headers such as `X-RateLimit-Remaining` or `Retry-After` tell you the state.

### Authentication

APIs must know who calls them. Common methods: an **API key** in a header (`X-API-Key: ...`), a **bearer token**
(`Authorization: Bearer ...`), and **OAuth 2.0**, where a user grants an app limited access and the app gets a token.
Keep secrets in **environment variables** or a secret manager, never in code or Git. Read them with `os.environ`.

### Reliable clients

The network fails. Always set a **timeout** (`requests.get(url, timeout=10)`). Check the status with
`raise_for_status()`. **Retry with exponential backoff** (wait 1 s, 2 s, 4 s) for temporary errors.
Make calls **idempotent** when you can, so a retry does not create duplicates. In tests, **mock** the API
(replace the network call with a fake) so the tests are fast and stable.

## Diagrams

### Package layout

```mermaid
graph TD
  R["brightline-tools/"] --> P["brightline/ (package)"]
  R --> T["tests/"]
  R --> Y["pyproject.toml"]
  P --> I["__init__.py"]
  P --> D["data.py — load CSV into dataclasses"]
  P --> M["metrics.py — pure functions"]
  P --> C["cli.py — argparse + logging"]
  T --> TM["test_metrics.py"]
  T --> TD["test_data.py"]
```

### Test-driven bug fix loop

```mermaid
flowchart LR
  A["Bug report"] --> B["Write a failing test"] --> C["Fix the code"] --> D["pytest -q: all pass"] --> E["Commit test + fix"]
```

### Request and response

```mermaid
sequenceDiagram
  participant C as Client (your code)
  participant S as API server
  C->>S: GET /latest?from=USD&to=EUR (headers: Accept, User-Agent)
  S-->>C: 200 OK + JSON body {"rates": {"EUR": 0.9}}
  C->>S: GET /orgs/x/repos?page=99
  S-->>C: 429 Too Many Requests (Retry-After: 30)
  Note over C: wait, then retry with backoff
```

### Capstone 1 architecture

```mermaid
flowchart LR
  A["orders.csv / customers.csv / order_items.csv"] --> B["brightline.data"]
  B --> C["brightline.metrics (account health)"]
  D["Frankfurter FX API"] -->|requests + retry| E["brightline.fx"]
  C --> F["brightline.report (Markdown)"]
  E --> F
  F --> G["reports/account-health.md"]
```

## Resources (free, official docs first)

- [Python Tutorial: Modules](https://docs.python.org/3/tutorial/modules.html)
- [Python Tutorial: Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python docs: dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [pytest: Get started](https://docs.pytest.org/en/stable/getting-started.html)
- [Python docs: argparse tutorial](https://docs.python.org/3/howto/argparse.html)
- [Python docs: Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [Ruff documentation](https://docs.astral.sh/ruff/)
- [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [MDN: HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
- [Requests: Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [GitHub REST API: Using pagination](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api)
- [GitHub REST API: Rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- [Frankfurter (free FX rates API, no key)](https://frankfurter.dev/)
- [curl manual](https://curl.se/docs/manual.html)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Create the brightline package · Model the data with dataclasses | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Unit tests with pytest · A command-line tool with logging | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Debug and lint · HTTP with curl | [labs/day-3.md](labs/day-3.md) |
| Thursday | Call an API from Python · Query parameters, pagination and retries | [labs/day-4.md](labs/day-4.md) |
| Friday | Capstone 1 (parts 1 and 2) | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 3` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Intensive week.** This week holds two weeks of the original plan. Each day has a Part A and a Part B (about 5 hours together). Use Sunday for overflow, and skip the optional reading in the resources if you run late.
