# Week 04 — Python II: data structures, functions, files and packages

**Phase:** Phase 1 — Engineering foundations (weeks 1–6)  
**Dates:** Mon 21 Dec 2026 to Sun 27 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customer data arrives as files and JSON. You must load it, group it, and turn it into answers.
This week you learn the four core data structures, write reusable functions, read and write CSV and JSON
safely, handle bad data without crashing, and manage packages in a virtual environment. These are the
daily tools of an FDE.

## Learning objectives

At the end of this week, you can:

- Choose between list, dict, set and tuple for a task.
- Write functions with parameters, default values and return values.
- Read CSV files with `csv.DictReader` and write JSON with `json.dump`.
- Handle bad input with try / except and raise your own errors.
- Create a virtual environment and install packages with pip and a requirements file.

## Study content

### Lists and tuples

A **list** holds items in order: `modes = ["Standard", "Same Day"]`. You can change it: `.append()`, `.sort()`.
Index from 0: `modes[0]`. Slices: `modes[1:3]`. A **tuple** is like a list but you cannot change it:
`point = (40.7, -74.0)`. Use tuples for fixed groups of values.

### Dictionaries and sets

A **dict** maps keys to values: `counts = {"Delivered": 4489}`. Read with `counts["Delivered"]` or
`counts.get("Lost", 0)`. Loop with `for key, value in counts.items():`. Dicts are the best tool to count and group.
A **set** holds unique items: `set(customer_ids)` removes repeats. `collections.Counter` counts items for you.

### Functions

A **function** is a named block of code that you can reuse. `def line_revenue(price, qty, discount=0.0):`
defines it. `return` sends a result back. Give functions clear names and one job each. Add a **docstring**
(a string on the first line) that says what the function does. Small functions are easy to test.

### Files: CSV and JSON

Use `with open(path) as f:` so Python closes the file for you. The `csv` module reads CSV correctly,
also when a value contains a comma in quotes. `csv.DictReader` gives each row as a dict with the header names.
**JSON** is the main data format of web APIs. `json.dump(obj, f, indent=2)` writes it. `json.load(f)` reads it.
Python dicts and lists map directly to JSON objects and arrays.

### Exceptions

`try:` runs code that can fail. `except ValueError:` handles one type of error. Catch only errors that you
expect, and log or count them. Do not hide all errors with a bare `except:`. Use `raise ValueError("...")`
to stop with a clear message when input is wrong. In customer work, bad rows are normal: count them, report them,
and continue.

### Virtual environments and pip

A **virtual environment** (venv) is a private folder of packages for one project.
`python3 -m venv .venv` creates it. `source .venv/bin/activate` turns it on. `pip install requests` installs a package.
`pip freeze > requirements.txt` records the versions. Another person runs `pip install -r requirements.txt`
to get the same setup. Never commit the `.venv` folder.

## Diagrams

### Pick a data structure

```mermaid
flowchart TD
  A{"What do you need?"} --> B["Ordered items, can change"] --> L["list"]
  A --> C["Look up a value by a key"] --> D["dict"]
  A --> E["Unique items only"] --> S["set"]
  A --> F["Fixed group of values"] --> T["tuple"]
```

### Load → validate → aggregate → save

```mermaid
flowchart LR
  A["CSV file"] -->|csv.DictReader| B["rows (dicts)"]
  B --> C{"valid row?"}
  C -- no --> X["bad_rows += 1"]
  C -- yes --> D["update dict totals"]
  D --> E["summary dict"] -->|json.dump| F["summary.json"]
```

## Resources (free, official docs first)

- [Python Tutorial: Data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Tutorial: Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python docs: csv module](https://docs.python.org/3/library/csv.html)
- [Python docs: json module](https://docs.python.org/3/library/json.html)
- [Python docs: venv](https://docs.python.org/3/library/venv.html)
- [Python Packaging User Guide: Installing packages](https://packaging.python.org/en/latest/tutorials/installing-packages/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Count and group with dicts and sets | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Functions for revenue | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Read CSV, write JSON | [labs/day-3.md](labs/day-3.md) |
| Thursday | Handle bad customer data | [labs/day-4.md](labs/day-4.md) |
| Friday | Virtual environment and packages | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 4` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
