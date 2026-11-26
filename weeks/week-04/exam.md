# Week 04 exam — Python II: data structures, functions, files and packages

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 4`

## Multiple-choice questions

### Q1. Which structure is best to count orders per status?

- A) dict
- B) tuple
- C) list
- D) str

### Q2. `set([1, 2, 2, 3])` gives:

- A) (1, 2, 3)
- B) {1, 2, 3}
- C) [1, 2, 2, 3]
- D) 3

### Q3. What does `d.get("x", 0)` do if key `x` is missing?

- A) Raises KeyError
- B) Adds x to d
- C) Returns None always
- D) Returns 0

### Q4. Why use `with open(...) as f:`?

- A) It reads JSON
- B) It is required for CSV
- C) Python closes the file automatically
- D) It is faster

### Q5. What does `csv.DictReader` give for each row?

- A) A JSON string
- B) A dict keyed by the header names
- C) A tuple
- D) A list of values

### Q6. Which is the best practice?

- A) `except:` around all code
- B) Never use try
- C) Catch the specific error you expect, such as ValueError
- D) Print and ignore every error

### Q7. What does `pip freeze > requirements.txt` do?

- A) Activates the venv
- B) Deletes packages
- C) Writes the installed package versions to a file
- D) Installs packages

### Q8. A function without `return` returns:

- A) An error
- B) 0
- C) None
- D) The last value

### Q9. Which JSON value maps to a Python dict?

- A) string
- B) object
- C) array
- D) number

### Q10. What does `if __name__ == "__main__":` allow?

- A) Running code only when the file is run directly, not when it is imported
- B) Defining a class
- C) Running two files at once
- D) Faster code

## Hands-on practical

### Revenue by category

Write `category_revenue.py`. Join `order_items.csv` with `products.csv` using a dict. Print the revenue (all statuses) per category, sorted from high to low, and write the same data to `category_revenue.json`.

**Steps:**

1. Load `{product_id: (category, unit_price)}`.
2. Loop over the items and add `line_revenue` to a dict by category.
3. Sort with `sorted(d.items(), key=lambda kv: kv[1], reverse=True)`.
4. Write JSON with 2 decimals.

**Check:**

```bash
python3 category_revenue.py && python3 -m json.tool category_revenue.json
```

**Pass when:** Technology 4,989,672.10, Furniture 4,080,905.10, Office Supplies 470,025.28, in that order.
