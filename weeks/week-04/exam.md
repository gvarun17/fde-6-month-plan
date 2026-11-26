# Week 04 exam — SQL: queries, joins, CTEs and window functions

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 4`

## Multiple-choice questions

### Q1. Which clause filters rows before grouping?

- A) ORDER BY
- B) WHERE
- C) HAVING
- D) LIMIT

### Q2. What does a primary key guarantee?

- A) The table is small
- B) Each row has a unique, non-null identifier
- C) The column is sorted
- D) The column is text

### Q3. `SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';` returns:

- A) All orders
- B) An error
- C) A list of cancelled orders
- D) The number of cancelled orders

### Q4. Which query is safe from SQL injection in Python sqlite3?

- A) con.execute("... WHERE id = ?", (x,))
- B) con.execute("... WHERE id = %s" % x)
- C) con.execute("... WHERE id = " + x)
- D) con.execute(f"... WHERE id = {x}")

### Q5. What does `LIKE 'Ph%'` match?

- A) Exactly 'Ph%'
- B) Text that starts with Ph
- C) Text that contains % only
- D) Text that ends with Ph

### Q6. Which join keeps all customers, even those without orders?

- A) INNER JOIN
- B) orders LEFT JOIN customers
- C) customers LEFT JOIN orders
- D) CROSS JOIN

### Q7. How do you find customers with no orders?

- A) HAVING COUNT(*) = 0 after INNER JOIN
- B) GROUP BY customer_id
- C) LEFT JOIN orders ... WHERE o.order_id IS NULL
- D) INNER JOIN ... WHERE order_id IS NULL

### Q8. What is a CTE?

- A) A transaction
- B) A type of index
- C) A named sub-query defined with WITH
- D) A constraint

### Q9. `RANK()` vs `ROW_NUMBER()` when two rows tie:

- A) Both give different numbers
- B) RANK gives the same rank to ties; ROW_NUMBER gives different numbers
- C) ROW_NUMBER gives ties the same number
- D) Neither works with ties

### Q10. What does `LAG(n) OVER (ORDER BY month)` return?

- A) The next month's n
- B) The max of n
- C) The total of n
- D) The previous month's n

## Hands-on practical

### Answer the customer's questions + Policy audit: Same Day deliveries

**Part A — Answer the customer's questions:** The Brightline operations manager sends you five questions. Write one SQL query per question in `week07_practical.sql`, with a comment that states the answer.

**Part B — Policy audit: Same Day deliveries:** Brightline's shipping policy says Same Day is only available in New York, Chicago, Dallas, Los Angeles and Seattle. Write one SQL query that counts Same Day orders outside these cities, and a second query that lists the top 3 cities with violations. Write a 3-sentence finding for the customer.

**Steps:**

1. (A) How many orders are still Shipped (not yet delivered)?
2. (A) Which ship mode has the most orders?
3. (A) How many products cost more than $500?
4. (A) How many customers are in the Corporate segment?
5. (A) How many orders were placed in December 2025?
6. (B) Join orders to customers.
7. (B) Filter `ship_mode = 'Same Day'` and `city NOT IN (...)`.
8. (B) Group by city for the second query.
9. (B) Write the finding: the number, the impact, and a suggested next step.

**Check:**

```bash
# Part A
sqlite3 ~/fde/repo/data/shop.db < week07_practical.sql
# Part B
sqlite3 ~/fde/repo/data/shop.db < same_day_audit.sql
```

**Pass when:** Part A: Answers: 311, Standard (3058), 13, 311, 334. Part B: 171 of 248 Same Day orders are outside the allowed cities. Top cities: Boston (24), Austin (21), San Francisco (20).
