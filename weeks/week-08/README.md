# Week 08 — SQL II: joins, CTEs, window functions and indexes

**Phase:** Phase 2 — Data and backend integration (weeks 7–12)  
**Dates:** Mon 18 Jan 2027 to Sun 24 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Real questions need data from many tables: "revenue per region", "customers who never ordered",
"return rate per ship mode". Joins, CTEs and window functions answer them. FDEs also find data problems
by comparing data with the customer's written rules. This week you write analytical SQL and learn how
indexes and transactions keep a database fast and correct.

## Learning objectives

At the end of this week, you can:

- Join tables with INNER JOIN and LEFT JOIN, and find missing matches (anti-join).
- Structure long queries with CTEs (WITH ... AS).
- Use window functions: ROW_NUMBER, RANK, LAG and running totals.
- Explain indexes and read a query plan with EXPLAIN QUERY PLAN.
- Use transactions (BEGIN, COMMIT, ROLLBACK) and constraints to protect data.

## Study content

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

- [SQLite: SELECT (joins)](https://www.sqlite.org/lang_select.html)
- [SQLite: Window functions](https://www.sqlite.org/windowfunctions.html)
- [PostgreSQL tutorial: Window functions](https://www.postgresql.org/docs/current/tutorial-window.html)
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html)
- [Use The Index, Luke! (free book on indexes)](https://use-the-index-luke.com/)
- [Select Star SQL (interactive)](https://selectstarsql.com/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | INNER JOIN: revenue by category and region | [labs/day-1.md](labs/day-1.md) |
| Tuesday | LEFT JOIN and anti-join | [labs/day-2.md](labs/day-2.md) |
| Wednesday | CTEs for readable analysis | [labs/day-3.md](labs/day-3.md) |
| Thursday | Window functions | [labs/day-4.md](labs/day-4.md) |
| Friday | Indexes, query plans and transactions | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 8` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
