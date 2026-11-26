# Week 04 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**Which clause filters rows before grouping?** → WHERE

WHERE runs before GROUP BY. HAVING filters groups after aggregation.

### Q2 — Answer: B

**What does a primary key guarantee?** → Each row has a unique, non-null identifier

A primary key identifies each row uniquely.

### Q3 — Answer: D

**`SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';` returns:** → The number of cancelled orders

COUNT(*) counts the rows that pass the WHERE filter.

### Q4 — Answer: A

**Which query is safe from SQL injection in Python sqlite3?** → con.execute("... WHERE id = ?", (x,))

Parameters keep data separate from the SQL code.

### Q5 — Answer: B

**What does `LIKE 'Ph%'` match?** → Text that starts with Ph

`%` matches any number of characters.

### Q6 — Answer: C

**Which join keeps all customers, even those without orders?** → customers LEFT JOIN orders

LEFT JOIN keeps every row of the left table.

### Q7 — Answer: C

**How do you find customers with no orders?** → LEFT JOIN orders ... WHERE o.order_id IS NULL

The anti-join pattern finds unmatched rows.

### Q8 — Answer: C

**What is a CTE?** → A named sub-query defined with WITH

CTEs make multi-step queries readable.

### Q9 — Answer: B

**`RANK()` vs `ROW_NUMBER()` when two rows tie:** → RANK gives the same rank to ties; ROW_NUMBER gives different numbers

RANK: 1, 1, 3. ROW_NUMBER: 1, 2, 3.

### Q10 — Answer: D

**What does `LAG(n) OVER (ORDER BY month)` return?** → The previous month's n

LAG reads the previous row in the window order.

## Practical — how to grade it

**Part A:** Expected: Shipped = 311; Standard = 3058; products > $500 = 13; Corporate customers = 311; December 2025 orders = 334. One point per correct query, 5 points total; pass at 4.

**Part B:** Expected: 171 violations out of 248 Same Day orders (69%). Top 3: Boston 24, Austin 21, San Francisco 20. A good finding says either the policy document is out of date or the checkout allows a mode it should not, and asks the customer which one is true. This is typical FDE work: data vs. written rules.
