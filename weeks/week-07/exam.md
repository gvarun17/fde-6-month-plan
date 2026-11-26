# Week 07 exam — SQL I: query customer data

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 7`

## Multiple-choice questions

### Q1. Which clause filters rows before grouping?

- A) LIMIT
- B) HAVING
- C) WHERE
- D) ORDER BY

### Q2. What does a primary key guarantee?

- A) Each row has a unique, non-null identifier
- B) The table is small
- C) The column is text
- D) The column is sorted

### Q3. `SELECT COUNT(*) FROM orders WHERE status = 'Cancelled';` returns:

- A) A list of cancelled orders
- B) An error
- C) The number of cancelled orders
- D) All orders

### Q4. Which query is safe from SQL injection in Python sqlite3?

- A) con.execute(f"... WHERE id = {x}")
- B) con.execute("... WHERE id = " + x)
- C) con.execute("... WHERE id = %s" % x)
- D) con.execute("... WHERE id = ?", (x,))

### Q5. What does `LIKE 'Ph%'` match?

- A) Text that contains % only
- B) Text that starts with Ph
- C) Text that ends with Ph
- D) Exactly 'Ph%'

### Q6. In which logical order does SQL run these clauses?

- A) SELECT, FROM, WHERE
- B) FROM, WHERE, GROUP BY, HAVING, SELECT
- C) GROUP BY, FROM, WHERE
- D) WHERE, FROM, SELECT

### Q7. How do you get the month from `'2025-12-31'` in SQLite?

- A) order_date.month
- B) strftime('%Y-%m', order_date)
- C) DATEPART(order_date)
- D) MONTH(order_date)

### Q8. What does HAVING COUNT(*) >= 10 do?

- A) Sorts by count
- B) Keeps groups with 10 or more rows
- C) Limits output to 10 rows
- D) Keeps rows with 10+ columns

### Q9. A foreign key `orders.customer_id` means:

- A) Each customer has one order
- B) customer_id is unique in orders
- C) Each order points to a customer
- D) Orders have no customers

### Q10. What does `ORDER BY revenue DESC LIMIT 1` return?

- A) The lowest revenue row
- B) The highest revenue row
- C) A random row
- D) All rows

## Hands-on practical

### Answer the customer's questions

The Brightline operations manager sends you five questions. Write one SQL query per question in `week07_practical.sql`, with a comment that states the answer.

**Steps:**

1. How many orders are still Shipped (not yet delivered)?
2. Which ship mode has the most orders?
3. How many products cost more than $500?
4. How many customers are in the Corporate segment?
5. How many orders were placed in December 2025?

**Check:**

```bash
sqlite3 ~/fde/repo/data/shop.db < week07_practical.sql
```

**Pass when:** Answers: 311, Standard (3058), 13, 311, 334.
