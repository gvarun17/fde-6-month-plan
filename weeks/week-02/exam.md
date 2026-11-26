# Week 02 exam — Python: basics, data structures, functions and files

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 2`

## Multiple-choice questions

### Q1. What is the type of the value `"42"`?

- A) bool
- B) str
- C) float
- D) int

### Q2. What does `10 // 4` return?

- A) 2.5
- B) 2
- C) 3
- D) 1

### Q3. Which line prints `Total: 97.20` when total = 97.2?

- A) print(Total: total)
- B) print(f"Total: {total:.2f}")
- C) print(f"Total: total")
- D) print("Total: " + total)

### Q4. Where do you start reading a traceback?

- A) The last line
- B) The middle
- C) The first line
- D) Tracebacks have no order

### Q5. What is wrong: `if x > 5 print(x)`?

- A) Missing quotes
- B) Nothing
- C) Missing colon and indentation
- D) `>` is invalid

### Q6. Which structure is best to count orders per status?

- A) dict
- B) tuple
- C) str
- D) list

### Q7. `set([1, 2, 2, 3])` gives:

- A) 3
- B) [1, 2, 2, 3]
- C) (1, 2, 3)
- D) {1, 2, 3}

### Q8. What does `d.get("x", 0)` do if key `x` is missing?

- A) Returns 0
- B) Raises KeyError
- C) Adds x to d
- D) Returns None always

### Q9. Why use `with open(...) as f:`?

- A) It reads JSON
- B) Python closes the file automatically
- C) It is required for CSV
- D) It is faster

### Q10. What does `csv.DictReader` give for each row?

- A) A JSON string
- B) A dict keyed by the header names
- C) A list of values
- D) A tuple

## Hands-on practical

### Ship-mode report with loops + Revenue by category

**Part A — Ship-mode report with loops:** Write `ship_report.py`. Read `orders.csv` with a loop (no extra libraries). Print the number of orders for each of the 4 ship modes, and the percent of all orders that are Same Day.

**Part B — Revenue by category:** Write `category_revenue.py`. Join `order_items.csv` with `products.csv` using a dict. Print the revenue (all statuses) per category, sorted from high to low, and write the same data to `category_revenue.json`.

**Steps:**

1. (A) Use four counter variables, one per ship mode.
2. (A) Skip the header line.
3. (A) Print each count and the percent with one decimal place.
4. (B) Load `{product_id: (category, unit_price)}`.
5. (B) Loop over the items and add `line_revenue` to a dict by category.
6. (B) Sort with `sorted(d.items(), key=lambda kv: kv[1], reverse=True)`.
7. (B) Write JSON with 2 decimals.

**Check:**

```bash
# Part A
python3 ship_report.py
# Part B
python3 category_revenue.py && python3 -m json.tool category_revenue.json
```

**Pass when:** Part A: Output shows Standard 3058, Second Class 971, First Class 723, Same Day 248 and Same Day 5.0%. Part B: Technology 4,989,672.10, Furniture 4,080,905.10, Office Supplies 470,025.28, in that order.
