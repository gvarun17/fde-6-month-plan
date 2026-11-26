# Week 04 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: A

**Which structure is best to count orders per status?** → dict

A dict maps each status (key) to its count (value).

### Q2 — Answer: B

**`set([1, 2, 2, 3])` gives:** → {1, 2, 3}

A set keeps only unique values.

### Q3 — Answer: D

**What does `d.get("x", 0)` do if key `x` is missing?** → Returns 0

`get` returns the default instead of raising an error.

### Q4 — Answer: C

**Why use `with open(...) as f:`?** → Python closes the file automatically

The context manager closes the file even if an error happens.

### Q5 — Answer: B

**What does `csv.DictReader` give for each row?** → A dict keyed by the header names

DictReader uses the first line as keys.

### Q6 — Answer: C

**Which is the best practice?** → Catch the specific error you expect, such as ValueError

Catch specific errors so real bugs are not hidden.

### Q7 — Answer: C

**What does `pip freeze > requirements.txt` do?** → Writes the installed package versions to a file

It records exact versions so others can reproduce the setup.

### Q8 — Answer: C

**A function without `return` returns:** → None

Python returns None when a function has no return statement.

### Q9 — Answer: B

**Which JSON value maps to a Python dict?** → object

JSON objects become dicts. JSON arrays become lists.

### Q10 — Answer: A

**What does `if __name__ == "__main__":` allow?** → Running code only when the file is run directly, not when it is imported

When you import the module, `__name__` is the module name, so the block does not run.

## Practical — how to grade it

Expected: Technology 4989672.10, Furniture 4080905.10, Office Supplies 470025.28. Small rounding differences (±0.01) are acceptable. Full marks if the order and the JSON file are correct.
