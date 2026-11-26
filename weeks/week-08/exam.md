# Week 08 exam — SQL II: joins, CTEs, window functions and indexes

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 8`

## Multiple-choice questions

### Q1. Which join keeps all customers, even those without orders?

- A) orders LEFT JOIN customers
- B) customers LEFT JOIN orders
- C) CROSS JOIN
- D) INNER JOIN

### Q2. How do you find customers with no orders?

- A) INNER JOIN ... WHERE order_id IS NULL
- B) HAVING COUNT(*) = 0 after INNER JOIN
- C) GROUP BY customer_id
- D) LEFT JOIN orders ... WHERE o.order_id IS NULL

### Q3. What is a CTE?

- A) A transaction
- B) A named sub-query defined with WITH
- C) A constraint
- D) A type of index

### Q4. `RANK()` vs `ROW_NUMBER()` when two rows tie:

- A) Both give different numbers
- B) RANK gives the same rank to ties; ROW_NUMBER gives different numbers
- C) ROW_NUMBER gives ties the same number
- D) Neither works with ties

### Q5. What does `LAG(n) OVER (ORDER BY month)` return?

- A) The previous month's n
- B) The total of n
- C) The next month's n
- D) The max of n

### Q6. What is a cost of an index?

- A) It deletes data
- B) Extra disk space and slightly slower writes
- C) Slower reads
- D) It breaks joins

### Q7. `EXPLAIN QUERY PLAN` shows `SCAN orders`. What does this mean?

- A) SQLite reads the whole table
- B) An index is used
- C) The table is empty
- D) The query failed

### Q8. After `BEGIN; UPDATE ...; ROLLBACK;` the data is:

- A) Changed
- B) Locked forever
- C) Unchanged
- D) Deleted

### Q9. Joining orders to order_items and then `COUNT(*)` counts:

- A) Customers
- B) Products
- C) Order lines
- D) Orders

### Q10. Which pattern computes a running total?

- A) SUM(x) OVER (ORDER BY month)
- B) COUNT(*) OVER ()
- C) SUM(x) GROUP BY month
- D) MAX(x)

## Hands-on practical

### Policy audit: Same Day deliveries

Brightline's shipping policy says Same Day is only available in New York, Chicago, Dallas, Los Angeles and Seattle. Write one SQL query that counts Same Day orders outside these cities, and a second query that lists the top 3 cities with violations. Write a 3-sentence finding for the customer.

**Steps:**

1. Join orders to customers.
2. Filter `ship_mode = 'Same Day'` and `city NOT IN (...)`.
3. Group by city for the second query.
4. Write the finding: the number, the impact, and a suggested next step.

**Check:**

```bash
sqlite3 ~/fde/repo/data/shop.db < same_day_audit.sql
```

**Pass when:** 171 of 248 Same Day orders are outside the allowed cities. Top cities: Boston (24), Austin (21), San Francisco (20).
