# Week 04 — SQL: queries, joins, CTEs and window functions

**Phase:** Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)  
**Dates:** Mon 21 Dec 2026 to Sun 27 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Every customer keeps its important data in databases. On day one at a customer site, an FDE is often
asked: "How many orders failed last week?" or "Which accounts are at risk?". You answer with SQL. SQL is also
how you check that your integration loaded the right data. This week you learn to select, filter, sort,
aggregate and group data, and to run SQL safely from Python.

Real questions need data from many tables: "revenue per region", "customers who never ordered",
"return rate per ship mode". Joins, CTEs and window functions answer them. FDEs also find data problems
by comparing data with the customer's written rules. This week you write analytical SQL and learn how
indexes and transactions keep a database fast and correct.

## Learning objectives

At the end of this week, you can:

- Explain tables, rows, columns, primary keys and data types.
- Write SELECT queries with WHERE, ORDER BY and LIMIT.
- Aggregate with COUNT, SUM, AVG, MIN, MAX and GROUP BY, and filter groups with HAVING.
- Create new columns with CASE and work with dates and text in SQLite.
- Run parameterized SQL from Python and explain SQL injection.
- Join tables with INNER JOIN and LEFT JOIN, and find missing matches (anti-join).
- Structure long queries with CTEs (WITH ... AS).
- Use window functions: ROW_NUMBER, RANK, LAG and running totals.
- Explain indexes and read a query plan with EXPLAIN QUERY PLAN.
- Use transactions (BEGIN, COMMIT, ROLLBACK) and constraints to protect data.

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

### Joins

A **join** combines rows from two tables on a condition. **INNER JOIN** keeps only rows that match in both tables.
**LEFT JOIN** keeps all rows from the left table and fills missing right-side values with NULL.
**Anti-join:** `LEFT JOIN ... WHERE right.id IS NULL` finds rows with no match, for example customers without orders.
Watch for **row multiplication**: joining orders to order_items gives one row per item, not per order.

### CTEs

A **CTE** (common table expression) names a sub-query: `WITH monthly AS (SELECT ...) SELECT * FROM monthly`.
CTEs make long queries readable, step by step. You can chain many CTEs, separated by commas.
Use them to build an answer the same way you explain it to a customer.

### Window functions

A **window function** calculates over a group of rows but keeps every row. Syntax: `func() OVER (PARTITION BY ... ORDER BY ...)`.
`ROW_NUMBER()` numbers rows. `RANK()` gives equal values the same rank. `LAG(x)` reads the previous row's value
(good for month-over-month change). `SUM(x) OVER (ORDER BY month)` is a running total.

### Indexes and query plans

An **index** is a sorted copy of one or more columns that points to the rows. It makes lookups fast, like an index in a book.
It costs disk space and slows writes a little. Create indexes on columns that you filter or join often:
`CREATE INDEX idx_orders_customer ON orders(customer_id);`. `EXPLAIN QUERY PLAN` shows whether SQLite uses
an index (`SEARCH ... USING INDEX`) or reads the whole table (`SCAN`).

### Transactions and constraints

A **transaction** groups changes so they all succeed or all fail (**atomicity**). `BEGIN; ... COMMIT;` saves.
`ROLLBACK;` undoes. **Constraints** protect data: `NOT NULL`, `UNIQUE`, `CHECK (quantity > 0)`, `FOREIGN KEY`.
In SQLite, foreign-key checks are on only after `PRAGMA foreign_keys = ON;`.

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

### INNER vs LEFT JOIN

```mermaid
flowchart LR
  subgraph INNER["INNER JOIN"]
    A1["customers with orders only"]
  end
  subgraph LEFT["LEFT JOIN"]
    B1["all customers"] --> B2["order columns NULL when no order"]
  end
  subgraph ANTI["LEFT JOIN + WHERE o.order_id IS NULL"]
    C1["customers with NO orders (3)"]
  end
```

### Window function: rank inside each category

```mermaid
flowchart TD
  P["product revenue rows"] --> PB["PARTITION BY category"]
  PB --> F["Furniture rows → ORDER BY revenue DESC → rank 1, 2, 3..."]
  PB --> O["Office Supplies rows → rank 1, 2, 3..."]
  PB --> T["Technology rows → rank 1, 2, 3..."]
  F --> R["WHERE rk = 1 → top product per category"]
  O --> R
  T --> R
```

## Resources (free, official docs first)

- [SQLite: SQL as understood by SQLite](https://www.sqlite.org/lang.html)
- [SQLite: Date and time functions](https://www.sqlite.org/lang_datefunc.html)
- [PostgreSQL tutorial (official)](https://www.postgresql.org/docs/current/tutorial.html) — chapter 2
- [SQLBolt interactive lessons](https://sqlbolt.com/) — lessons 1–12
- [Python docs: sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [SQLite: SELECT (joins)](https://www.sqlite.org/lang_select.html)
- [SQLite: Window functions](https://www.sqlite.org/windowfunctions.html)
- [PostgreSQL tutorial: Window functions](https://www.postgresql.org/docs/current/tutorial-window.html)
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html)
- [Use The Index, Luke! (free book on indexes)](https://use-the-index-luke.com/)
- [Select Star SQL (interactive)](https://selectstarsql.com/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | SELECT, WHERE, ORDER BY, LIMIT · Aggregates and GROUP BY | [labs/day-1.md](labs/day-1.md) |
| Tuesday | HAVING and CASE · Dates and text | [labs/day-2.md](labs/day-2.md) |
| Wednesday | SQL from Python and SQL injection · INNER JOIN: revenue by category and region | [labs/day-3.md](labs/day-3.md) |
| Thursday | LEFT JOIN and anti-join · CTEs for readable analysis | [labs/day-4.md](labs/day-4.md) |
| Friday | Window functions · Indexes, query plans and transactions | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 4` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Intensive week.** This week holds two weeks of the original plan. Each day has a Part A and a Part B (about 5 hours together). Use Sunday for overflow, and skip the optional reading in the resources if you run late.
