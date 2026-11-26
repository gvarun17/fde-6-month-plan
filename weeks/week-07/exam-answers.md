# Week 07 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**Which clause filters rows before grouping?** → WHERE

WHERE runs before GROUP BY. HAVING filters groups after aggregation.

### Q2 — Answer: A

**What does a primary key guarantee?** → Each row has a unique, non-null identifier

A primary key identifies each row uniquely.

### Q3 — Answer: C

**`SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';` returns:** → The number of cancelled orders

COUNT(*) counts the rows that pass the WHERE filter.

### Q4 — Answer: D

**Which query is safe from SQL injection in Python sqlite3?** → con.execute("... WHERE id = ?", (x,))

Parameters keep data separate from the SQL code.

### Q5 — Answer: B

**What does `LIKE 'Ph%'` match?** → Text that starts with Ph

`%` matches any number of characters.

### Q6 — Answer: B

**In which logical order does SQL run these clauses?** → FROM, WHERE, GROUP BY, HAVING, SELECT

This is why you cannot use a SELECT alias inside WHERE in most databases.

### Q7 — Answer: B

**How do you get the month from `'2025-12-31'` in SQLite?** → strftime('%Y-%m', order_date)

SQLite uses strftime. PostgreSQL uses `date_trunc` or `to_char`.

### Q8 — Answer: B

**What does HAVING COUNT(*) >= 10 do?** → Keeps groups with 10 or more rows

HAVING filters aggregated groups.

### Q9 — Answer: C

**A foreign key `orders.customer_id` means:** → Each order points to a customer

Many orders can point to one customer.

### Q10 — Answer: B

**What does `ORDER BY revenue DESC LIMIT 1` return?** → The highest revenue row

DESC sorts high to low, LIMIT 1 takes the first.

## Practical — how to grade it

Expected: Shipped = 311; Standard = 3058; products > $500 = 13; Corporate customers = 311; December 2025 orders = 334. One point per correct query, 5 points total; pass at 4.
