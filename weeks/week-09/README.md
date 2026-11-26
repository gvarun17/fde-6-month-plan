# Week 09 — Build APIs with FastAPI

**Phase:** Phase 2 — Data and backend integration (weeks 7–12)  
**Dates:** Mon 25 Jan 2027 to Sun 31 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

FDEs often build the "glue" service between the product and the customer: an API that exposes
customer data to an AI assistant, or receives events from the customer's systems. FastAPI is the most common
Python framework for this in AI companies. This week you build a tested, documented, secured API on top
of the Brightline database.

## Learning objectives

At the end of this week, you can:

- Create a FastAPI app with path and query parameters and run it locally.
- Validate input and shape output with Pydantic models.
- Return correct status codes (200, 201, 401, 404, 422).
- Protect endpoints with an API-key dependency and add pagination.
- Test the API with FastAPI's TestClient and pytest.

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

## Resources (free, official docs first)

- [FastAPI tutorial: First steps](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI: Path and query parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
- [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [FastAPI: Testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [Pydantic documentation](https://docs.pydantic.dev/latest/)
- [Reference solution in this repo](../../solutions/week-09-orders-api/) — use only when stuck

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Hello FastAPI | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Endpoints over the database | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Pydantic models and status codes | [labs/day-3.md](labs/day-3.md) |
| Thursday | API-key security | [labs/day-4.md](labs/day-4.md) |
| Friday | Test the API | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 9` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
