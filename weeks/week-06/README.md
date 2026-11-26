# Week 06 — HTTP, REST APIs and Capstone 1

**Phase:** Phase 1 — Engineering foundations (weeks 1–6)  
**Dates:** Mon 04 Jan 2027 to Sun 10 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Most FDE work is integration: you connect the product to the customer's systems through APIs.
You must understand HTTP, read API documentation, authenticate, handle errors, rate limits and pagination,
and write a client that does not break when the network is slow. This week ends Phase 1 with Capstone 1:
an account-health report tool that combines customer data with a live API.

## Learning objectives

At the end of this week, you can:

- Explain HTTP requests and responses: method, URL, headers, body and status code.
- Call REST APIs with curl and with Python `requests`.
- Use query parameters, pagination and authentication headers.
- Add timeouts, retries with backoff, and clear error handling to an API client.
- Mock an API in tests so tests run without the network.
- Ship Capstone 1: a tested CLI that produces a Markdown report.

## Study content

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
| Monday | HTTP with curl | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Call an API from Python | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Query parameters, pagination and retries | [labs/day-3.md](labs/day-3.md) |
| Thursday | Capstone 1, part 1 — account health metrics | [labs/day-4.md](labs/day-4.md) |
| Friday | Capstone 1, part 2 — tests, report and publish | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 6` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
