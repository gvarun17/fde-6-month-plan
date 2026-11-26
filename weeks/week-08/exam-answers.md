# Week 08 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**Which join keeps all customers, even those without orders?** → customers LEFT JOIN orders

LEFT JOIN keeps every row of the left table.

### Q2 — Answer: D

**How do you find customers with no orders?** → LEFT JOIN orders ... WHERE o.order_id IS NULL

The anti-join pattern finds unmatched rows.

### Q3 — Answer: B

**What is a CTE?** → A named sub-query defined with WITH

CTEs make multi-step queries readable.

### Q4 — Answer: B

**`RANK()` vs `ROW_NUMBER()` when two rows tie:** → RANK gives the same rank to ties; ROW_NUMBER gives different numbers

RANK: 1, 1, 3. ROW_NUMBER: 1, 2, 3.

### Q5 — Answer: A

**What does `LAG(n) OVER (ORDER BY month)` return?** → The previous month's n

LAG reads the previous row in the window order.

### Q6 — Answer: B

**What is a cost of an index?** → Extra disk space and slightly slower writes

Indexes speed reads but must be updated on every write.

### Q7 — Answer: A

**`EXPLAIN QUERY PLAN` shows `SCAN orders`. What does this mean?** → SQLite reads the whole table

SCAN is a full table scan; SEARCH uses an index.

### Q8 — Answer: C

**After `BEGIN; UPDATE ...; ROLLBACK;` the data is:** → Unchanged

ROLLBACK undoes all changes in the transaction.

### Q9 — Answer: C

**Joining orders to order_items and then `COUNT(*)` counts:** → Order lines

The join creates one row per item. Use COUNT(DISTINCT o.order_id) for orders.

### Q10 — Answer: A

**Which pattern computes a running total?** → SUM(x) OVER (ORDER BY month)

A window SUM with ORDER BY accumulates row by row.

## Practical — how to grade it

Expected: 171 violations out of 248 Same Day orders (69%). Top 3: Boston 24, Austin 21, San Francisco 20. A good finding says either the policy document is out of date or the checkout allows a mode it should not, and asks the customer which one is true. This is typical FDE work: data vs. written rules.
