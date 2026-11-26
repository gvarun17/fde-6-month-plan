# Week 05 exam — Python III: modules, classes, tests and command-line tools

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 5`

## Multiple-choice questions

### Q1. What makes a folder a regular Python package?

- A) A `main.py` file
- B) An `__init__.py` file
- C) A README
- D) A `.venv` folder

### Q2. What does `@dataclass` generate for you?

- A) A CLI
- B) `__init__`, `__repr__` and `__eq__`
- C) A database table
- D) Unit tests

### Q3. Which file name does pytest find automatically?

- A) metrics_check.py
- B) check.py
- C) tests.txt
- D) test_metrics.py

### Q4. What is `tmp_path` in pytest?

- A) A slow test
- B) A fixture that gives a temporary folder
- C) A config file
- D) An environment variable

### Q5. Which log level is for normal progress messages?

- A) DEBUG
- B) ERROR
- C) CRITICAL
- D) INFO

### Q6. Do type hints stop a program from running with a wrong type?

- A) Yes, always
- B) Only for ints
- C) No, tools check them, Python does not enforce them at run time
- D) Only in classes

### Q7. `python -m brightline.cli` does what?

- A) Installs brightline
- B) Runs the module cli inside package brightline
- C) Tests brightline
- D) Deletes cli.py

### Q8. Why write a test when you fix a bug?

- A) Git requires it
- B) Tests make code faster
- C) So the bug cannot come back without a failing test
- D) To use more files

### Q9. What does `frozen=True` in a dataclass do?

- A) Saves objects to disk
- B) Makes it faster to import
- C) Makes objects immutable
- D) Removes type hints

### Q10. What does `ruff check .` do?

- A) Runs tests
- B) Formats JSON
- C) Finds style problems and simple bugs
- D) Deploys code

## Hands-on practical

### Top customers feature with tests

Add `top_customers(orders, n)` to `metrics.py`. It returns the `n` customer IDs with the most orders, as a list of `(customer_id, count)` tuples, sorted by count (high to low) and then by ID (low to high). Add a CLI option `--top N`.

**Steps:**

1. Write the test first with a fake list of 6 orders.
2. Implement the function with `collections.Counter`.
3. Add `--top` to the CLI.
4. Run ruff and pytest. Commit and push.

**Check:**

```bash
python -m brightline.cli --top 3
pytest -q
```

**Pass when:** `--top 3` prints customers 572, 701 and 955 with 13 orders each, and all tests pass.
