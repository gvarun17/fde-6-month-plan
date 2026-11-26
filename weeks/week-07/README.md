# Week 07 — SQL I: query customer data

**Phase:** Phase 2 — Data and backend integration (weeks 7–12)  
**Dates:** Mon 11 Jan 2027 to Sun 17 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Every customer keeps its important data in databases. On day one at a customer site, an FDE is often
asked: "How many orders failed last week?" or "Which accounts are at risk?". You answer with SQL. SQL is also
how you check that your integration loaded the right data. This week you learn to select, filter, sort,
aggregate and group data, and to run SQL safely from Python.

## Learning objectives

At the end of this week, you can:

- Explain tables, rows, columns, primary keys and data types.
- Write SELECT queries with WHERE, ORDER BY and LIMIT.
- Aggregate with COUNT, SUM, AVG, MIN, MAX and GROUP BY, and filter groups with HAVING.
- Create new columns with CASE and work with dates and text in SQLite.
- Run parameterized SQL from Python and explain SQL injection.

## Study content

### Relational databases

A **relational database** stores data in **tables**. A table has **columns** (fields with a type) and **rows**
(records). A **primary key** identifies each row, for example `order_id`. A **foreign key** points to a row in
another table, for example `orders.customer_id` → `customers.customer_id`. **SQLite** is a small database in
one file (`shop.db`). **PostgreSQL** is a full server database. Most SQL works the same in both.

### SELECT, WHERE, ORDER BY, LIMIT

`SELECT col1, col2 FROM table` reads columns. `WHERE` filters rows: `WHERE state = 'TX' AND segment = 'Corporate'`.
Use `IN ('A','B')`, `BETWEEN`, `LIKE 'Ph%'` and `IS NULL`. `ORDER BY col DESC` sorts. `LIMIT 10` returns
the first 10 rows. SQL runs in this logical order: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.

### Aggregates and GROUP BY

**Aggregate functions** turn many rows into one value: `COUNT(*)`, `SUM(x)`, `AVG(x)`, `MIN(x)`, `MAX(x)`.
`GROUP BY region` gives one result row per region. Every selected column must be in the GROUP BY or inside
an aggregate. `HAVING` filters groups after aggregation: `HAVING COUNT(*) > 100`. `WHERE` filters rows before.

### CASE, dates and text

`CASE WHEN unit_price > 500 THEN 'Premium' WHEN unit_price > 100 THEN 'Mid' ELSE 'Budget' END` creates a
category column. SQLite stores dates as text (`'2025-12-31'`). Use `strftime('%Y-%m', order_date)` for the month
and `julianday(a) - julianday(b)` for the number of days between dates. Text functions: `UPPER`, `LOWER`,
`TRIM`, `SUBSTR`, `||` (join text).

### SQL from code, safely

In Python, `sqlite3.connect(path)` opens a database. `con.execute(sql, params)` runs a query.
**Always use parameters** (`?` in SQLite, `%s` in psycopg) for values that come from users. Never build SQL with
f-strings. If you do, an input such as `1 OR 1=1` changes the query. This attack is called **SQL injection**.

## Diagrams

### Brightline schema (ER diagram)

```mermaid
erDiagram
  CUSTOMERS ||--o{ ORDERS : places
  ORDERS ||--|{ ORDER_ITEMS : contains
  PRODUCTS ||--o{ ORDER_ITEMS : "is sold in"
  ORDERS ||--o| RETURNS : "may have"
  CUSTOMERS {
    int customer_id PK
    text region
    text segment
  }
  ORDERS {
    int order_id PK
    text order_date
    int customer_id FK
    text ship_mode
    text status
  }
  ORDER_ITEMS {
    int order_id FK
    int line_no
    int product_id FK
    int quantity
    real discount
  }
  PRODUCTS {
    int product_id PK
    text category
    real unit_price
  }
  RETURNS {
    int order_id FK
    text reason
  }
```

### Logical order of a SQL query

```mermaid
flowchart LR
  F["FROM"] --> W["WHERE"] --> G["GROUP BY"] --> H["HAVING"] --> S["SELECT"] --> O["ORDER BY"] --> L["LIMIT"]
```

## Resources (free, official docs first)

- [SQLite: SQL as understood by SQLite](https://www.sqlite.org/lang.html)
- [SQLite: Date and time functions](https://www.sqlite.org/lang_datefunc.html)
- [PostgreSQL tutorial (official)](https://www.postgresql.org/docs/current/tutorial.html) — chapter 2
- [SQLBolt interactive lessons](https://sqlbolt.com/) — lessons 1–12
- [Python docs: sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | SELECT, WHERE, ORDER BY, LIMIT | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Aggregates and GROUP BY | [labs/day-2.md](labs/day-2.md) |
| Wednesday | HAVING and CASE | [labs/day-3.md](labs/day-3.md) |
| Thursday | Dates and text | [labs/day-4.md](labs/day-4.md) |
| Friday | SQL from Python and SQL injection | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 7` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
